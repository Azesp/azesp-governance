using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using Azesp.Abstractions;

// Fixture-local representations only. Each builds the same already validated path.
internal static class IdentifierProbe
{
    private readonly record struct Local(string Path) : IIdentifier
    {
        public string Value() => Path;
    }

    private sealed record Composite(IIdentifier Parent, string Segment) : IIdentifier
    {
        public string Value() => Parent.Value() + "." + Segment;
    }

    private static void Measure(string name, Func<string> read)
    {
        const int count = 100_000;
        const string expected = "goodlooks.admin.item_2.unit-price";
        for (int i = 0; i < 1000; i++)
            if (read() != expected) throw new InvalidOperationException(name);
        long before = GC.GetAllocatedBytesForCurrentThread();
        long start = Stopwatch.GetTimestamp();
        long length = 0;
        for (int i = 0; i < count; i++) length += read().Length;
        var elapsed = Stopwatch.GetElapsedTime(start);
        long bytes = GC.GetAllocatedBytesForCurrentThread() - before;
        if (length != count * expected.Length) throw new InvalidOperationException(name);
        Console.WriteLine($"{name}: {bytes / (double)count:F1} B/op, {elapsed.TotalNanoseconds / count:F1} ns/op");
    }

    public static void Run()
    {
        var parts = new[] { "goodlooks", "admin", "item_2", "unit-price" };
        var native = string.Join(".", parts);
        var local = new Local(native);
        IIdentifier composite = new Local(parts[0]);
        foreach (var part in parts[1..]) composite = new Composite(composite, part);
        var siblings = new HashSet<string>(StringComparer.Ordinal) { parts[3] };
        if (siblings.Add(parts[3])) throw new InvalidOperationException("duplicate sibling");
        foreach (var locale in new[] { "tr-TR", "en-US" })
        {
            CultureInfo.CurrentCulture = CultureInfo.GetCultureInfo(locale);
            if (composite.Value() != native || local.Value() != native)
                throw new InvalidOperationException("locale-dependent identity");
        }
        var rows = new[] { (native, "row-a"), (native, "row-b") };
        if (rows[0] == rows[1] || rows[0].Item1 != rows[1].Item1)
            throw new InvalidOperationException("instance scope");
        Measure("native", () => native);
        Measure("immutable", local.Value);
        Measure("composite", composite.Value);
    }
}
