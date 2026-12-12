using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Reflection;
using System.Runtime.CompilerServices;
using Azesp.Attributes;

internal static class ContractProbe
{
    private static void Check(bool condition, string reason)
    {
        if (!condition) throw new InvalidOperationException(reason);
    }

    // Read CustomAttributeData so the reference-only placeholder constructor never runs.
    private static bool Marked(PropertyInfo p) =>
        p.CustomAttributes.Any(a => a.AttributeType == typeof(SensitiveAttribute));

    private static List<string> Reflect(Type type)
    {
        var nullability = new NullabilityInfoContext();
        var slots = new Dictionary<string, PropertyInfo>(StringComparer.OrdinalIgnoreCase);
        var hierarchy = new Stack<Type>();
        for (Type? t = type; t != null; t = t.BaseType) hierarchy.Push(t);
        foreach (var t in hierarchy)
        {
            foreach (var p in t.GetProperties(BindingFlags.Instance | BindingFlags.Public | BindingFlags.DeclaredOnly))
            {
                if (p.SetMethod is not { IsPublic: true } setter || p.GetIndexParameters().Length != 0)
                    continue;
                if (slots.TryGetValue(p.Name, out var parent))
                {
                    Check(parent.SetMethod!.GetBaseDefinition() == setter.GetBaseDefinition(), "R0301");
                    Check(!Marked(parent) || Marked(p), "R0302");
                }
                slots[p.Name] = p;
            }
        }

        var rows = new List<string>();
        var names = new HashSet<string>(slots.Keys, StringComparer.OrdinalIgnoreCase);
        foreach (var p in slots.Values)
        {
            var aliases = p.CustomAttributes.Where(a => a.AttributeType == typeof(BindingAliasAttribute))
                .Select(a => (string?)a.ConstructorArguments[0].Value).OrderBy(s => s, StringComparer.Ordinal).ToArray();
            foreach (var alias in aliases)
            {
                if (string.IsNullOrEmpty(alias) || !char.IsAsciiLetter(alias[0]) ||
                    alias.Any(c => !char.IsAsciiLetterOrDigit(c) && c != '-' && c != '_'))
                    throw new InvalidOperationException("R0304");
                Check(names.Add(alias), "R0303");
            }
            bool nullable = nullability.Create(p).WriteState == NullabilityState.Nullable;
            bool required = p.IsDefined(typeof(RequiredMemberAttribute), false);
            rows.Add($"{type.Name}:{p.Name}:{string.Join(",", aliases)}:{Marked(p)}:{nullable}:{required}");
        }
        return rows;
    }

    private static void Reject(Type type, string code)
    {
        try { Reflect(type); }
        catch (InvalidOperationException ex) when (ex.Message == code) { return; }
        throw new InvalidOperationException($"Accepted {type.Name}");
    }

    private static void VerifyMetadata()
    {
        string[] expected = {
            "Profile:Endpoint:host,server:False:False:False",
            "Profile:Token:key:True:True:False",
            "Profile:Label::False:True:True",
            "Profile:Timeout::False:False:False",
            "Profile:Region::False:True:False",
            "Profile:WriteOnly::False:True:False",
            "Profile:PrivateRead::False:False:False"
        };
        Reject(typeof(Hidden), "R0301");
        Reject(typeof(CaseHidden), "R0301");
        Reject(typeof(Unmarked), "R0302");
        Reject(typeof(Restored), "R0302");
        Reject(typeof(CanonicalCollision), "R0303");
        Reject(typeof(AliasCollision), "R0303");
        Reject(typeof(DuplicateAlias), "R0303");
        Reject(typeof(SelfCollision), "R0303");
        Reject(typeof(InvalidAlias), "R0304");
        Array.Sort(expected, StringComparer.Ordinal);
        var reflected = Reflect(typeof(Profile)).OrderBy(s => s, StringComparer.Ordinal);
        Check(expected.SequenceEqual(reflected), "reflection differs from expected metadata");
        Check(expected.SequenceEqual(Probe.Metadata.Split('|')), "generated metadata mismatch");
    }

    // A small contract oracle for this profile only. The generator emits metadata, not a binder.
    private static string Outcome(params (string Key, string? Value)[] inputs)
    {
        var rows = Probe.Metadata.Split('|').Where(s => s.StartsWith("Profile:", StringComparison.Ordinal))
            .Select(s => s.Split(':')).ToArray();
        var names = new Dictionary<string, string[]>(StringComparer.OrdinalIgnoreCase);
        foreach (var row in rows)
        {
            names.Add(row[1], row);
            foreach (string alias in row[2].Split(',', StringSplitOptions.RemoveEmptyEntries))
                names.Add(alias, row);
        }
        var provided = new Dictionary<string, string?>();
        foreach (var (key, value) in inputs)
        {
            if (!names.TryGetValue(key, out var row)) return "unknown";
            if (!provided.TryAdd(row[1], value)) return "duplicate";
            if (value is null && !bool.Parse(row[4])) return "null";
        }
        if (rows.Any(r => bool.Parse(r[5]) && !provided.ContainsKey(r[1]))) return "missing";
        var defaults = new Profile { Label = provided["Label"] };
        var region = provided.GetValueOrDefault("Region", defaults.Region);
        int timeout = defaults.Timeout;
        if (provided.TryGetValue("Timeout", out var raw) &&
            !int.TryParse(raw, NumberStyles.Integer, CultureInfo.InvariantCulture, out timeout))
            return "invalid";
        if (region is not null && region != defaults.Region) return "explicit";
        return (region is null ? "null-region" : "default-region") + ":" + timeout;
    }

    public static void Main()
    {
        VerifyMetadata();
        (string, string?) label = ("Label", null);
        Check(Outcome() == "missing", "required nullable property omitted");
        Check(Outcome(label) == "default-region:30", "explicit nullable or defaults");
        Check(Outcome(label, ("Region", null)) == "null-region:30", "explicit null");
        Check(Outcome(label, ("Region", "other")) == "explicit", "explicit region");
        Check(Outcome(label, ("Timeout", "0")) == "default-region:0", "zero");
        Check(Outcome(label, ("Timeout", null)) == "null", "null integer");
        Check(Outcome(label, ("host", null)) == "null", "null alias");
        Check(Outcome(label, ("host", "x"), ("Endpoint", "x")) == "duplicate", "duplicate");
        Check(Outcome(label, ("SERVER", "x")) == "default-region:30", "inherited alias");
        Check(Outcome(label, ("legacy", "SYNTHETIC_PRIVATE")) == "unknown", "override");
        Check(Outcome(label, ("key", "SYNTHETIC_PRIVATE")) == "default-region:30", "marker");
        Check(Outcome(label, ("Timeout", "SYNTHETIC_PRIVATE")) == "invalid", "conversion");
        Console.WriteLine("Generator and reflection agree. Binding examples passed.");
        IdentifierProbe.Run();
    }
}
