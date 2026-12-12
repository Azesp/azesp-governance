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

    private static IEnumerable<string> Reflect(Type type)
    {
        var nullability = new NullabilityInfoContext();
        var slots = new Dictionary<string, PropertyInfo>(StringComparer.OrdinalIgnoreCase);
        for (Type? t = type; t != null; t = t.BaseType)
        {
            foreach (var p in t.GetProperties(BindingFlags.Instance | BindingFlags.Public | BindingFlags.DeclaredOnly))
            {
                if (slots.TryGetValue(p.Name, out var leaf))
                {
                    if (leaf.GetMethod!.GetBaseDefinition() != p.GetMethod!.GetBaseDefinition())
                        yield return $"{type.Name}:{leaf.Name}:shadow";
                    else if (Marked(p) && !Marked(leaf))
                        yield return $"{type.Name}:{leaf.Name}:lost-marker";
                    continue;
                }
                slots.Add(p.Name, p);
                var aliases = p.CustomAttributes.Where(a => a.AttributeType == typeof(BindingAliasAttribute))
                    .Select(a => (string)a.ConstructorArguments[0].Value!).OrderBy(s => s, StringComparer.Ordinal);
                bool nullable = nullability.Create(p).WriteState == NullabilityState.Nullable;
                bool required = p.IsDefined(typeof(RequiredMemberAttribute), false);
                yield return $"{type.Name}:{p.Name}:{string.Join(",", aliases)}:{Marked(p)}:{nullable}:{required}";
            }
        }
    }

    private static void VerifyMetadata()
    {
        string[] expected = {
            "Profile:Endpoint:host,server:False:False:False",
            "Profile:Token:key:True:True:False",
            "Profile:Label::False:True:True",
            "Profile:Timeout::False:False:False",
            "Profile:Region::False:True:False",
            "Hidden:Endpoint::False:False:False", "Hidden:Endpoint:shadow",
            "Hidden:Token:legacy:True:True:False",
            "Unmarked:Token::False:True:False", "Unmarked:Token:lost-marker",
            "Unmarked:Endpoint:host,server:False:False:False"
        };
        Array.Sort(expected, StringComparer.Ordinal);
        var reflected = new[] { typeof(Profile), typeof(Hidden), typeof(Unmarked) }
            .SelectMany(Reflect).OrderBy(s => s, StringComparer.Ordinal);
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
