// Test-only generator for sealed fixture models in the global namespace.
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;

[Generator]
public sealed class ProbeGenerator : IIncrementalGenerator
{
    private static bool Marked(IPropertySymbol p) => p.GetAttributes().Any(a =>
        a.AttributeClass?.ToDisplayString() == "Azesp.Attributes.SensitiveAttribute");

    private static string? Inspect(INamedTypeSymbol model, List<string> rows)
    {
        var slots = new Dictionary<string, IPropertySymbol>(StringComparer.OrdinalIgnoreCase);
        var hierarchy = new Stack<INamedTypeSymbol>();
        for (var t = model; t != null; t = t.BaseType) hierarchy.Push(t);
        foreach (var type in hierarchy)
        {
            foreach (var p in type.GetMembers().OfType<IPropertySymbol>())
            {
                if (p.IsStatic || p.IsIndexer || p.SetMethod?.DeclaredAccessibility != Accessibility.Public)
                    continue;
                if (slots.TryGetValue(p.Name, out var parent))
                {
                    if (!SymbolEqualityComparer.Default.Equals(p.OverriddenProperty, parent)) return "R0301";
                    if (Marked(parent) && !Marked(p)) return "R0302";
                }
                slots[p.Name] = p;
            }
        }

        var names = new HashSet<string>(slots.Keys, StringComparer.OrdinalIgnoreCase);
        foreach (var p in slots.Values)
        {
            var aliases = p.GetAttributes().Where(a =>
                a.AttributeClass?.ToDisplayString() == "Azesp.Attributes.BindingAliasAttribute")
                .Select(a => (string?)a.ConstructorArguments[0].Value)
                .OrderBy(s => s, StringComparer.Ordinal).ToArray();
            foreach (var alias in aliases)
            {
                if (alias == null || !Regex.IsMatch(alias, @"\A[A-Za-z][A-Za-z0-9_-]*\z")) return "R0304";
                if (!names.Add(alias)) return "R0303";
            }
            bool nullable = p.NullableAnnotation == NullableAnnotation.Annotated;
            rows.Add($"{model.Name}:{p.Name}:{string.Join(",", aliases)}:{Marked(p)}:{nullable}:{p.IsRequired}");
        }
        return null;
    }

    public void Initialize(IncrementalGeneratorInitializationContext context)
    {
        context.RegisterSourceOutput(context.CompilationProvider, (output, compilation) =>
        {
            var lines = new List<string>();
            var failed = false;
            foreach (var model in compilation.Assembly.GlobalNamespace.GetTypeMembers()
                .Where(t => t.IsSealed && t.TypeKind == TypeKind.Class && !t.IsStatic))
            {
                var code = Inspect(model, lines);
                if (code == null) continue;
                failed = true;
                var rule = new DiagnosticDescriptor(code, "Invalid fixture", "Rejected {0}",
                    "Pilot", DiagnosticSeverity.Error, true);
                output.ReportDiagnostic(Diagnostic.Create(rule, model.Locations[0], model.Name));
            }
            if (failed) return;
            lines.Sort(StringComparer.Ordinal);
            var literal = Microsoft.CodeAnalysis.CSharp.SymbolDisplay.FormatLiteral(string.Join("|", lines), true);
            output.AddSource("Probe.g.cs", $"internal static class Probe {{ public const string Metadata = {literal}; }}");
        });
    }
}
