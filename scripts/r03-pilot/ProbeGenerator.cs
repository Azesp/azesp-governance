// Test-only generator. Describe the fixed fixture models, never a product binder.
using System;
using System.Collections.Generic;
using System.Linq;
using Microsoft.CodeAnalysis;

[Generator]
public sealed class ProbeGenerator : IIncrementalGenerator
{
    public void Initialize(IncrementalGeneratorInitializationContext context)
    {
        context.RegisterSourceOutput(context.CompilationProvider, (output, compilation) =>
        {
            var lines = new List<string>();
            foreach (var name in new[] { "Profile", "Hidden", "Unmarked" })
            {
                var model = compilation.GetTypeByMetadataName(name)!;
                var seen = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
                for (var type = model; type != null; type = type.BaseType)
                {
                    foreach (var prop in type.GetMembers().OfType<IPropertySymbol>())
                    {
                        if (!seen.Add(prop.Name)) continue;
                        var slot = prop;
                        var sensitive = false;
                        for (var ancestor = type; ancestor != null; ancestor = ancestor.BaseType)
                        {
                            foreach (var member in ancestor.GetMembers().OfType<IPropertySymbol>())
                            {
                                if (!StringComparer.OrdinalIgnoreCase.Equals(prop.Name, member.Name)) continue;
                                if (!SymbolEqualityComparer.Default.Equals(slot, member))
                                {
                                    lines.Add($"{name}:{prop.Name}:shadow");
                                    continue;
                                }
                                sensitive |= member.GetAttributes().Any(a =>
                                    a.AttributeClass?.ToDisplayString() == "Azesp.Attributes.SensitiveAttribute");
                                if (slot.OverriddenProperty != null) slot = slot.OverriddenProperty;
                            }
                        }
                        var attrs = prop.GetAttributes();
                        var aliases = attrs.Where(a =>
                            a.AttributeClass?.ToDisplayString() == "Azesp.Attributes.BindingAliasAttribute")
                            .Select(a => (string)a.ConstructorArguments[0].Value!)
                            .OrderBy(s => s, StringComparer.Ordinal);
                        bool marked = attrs.Any(a =>
                            a.AttributeClass?.ToDisplayString() == "Azesp.Attributes.SensitiveAttribute");
                        bool nullable = prop.NullableAnnotation == NullableAnnotation.Annotated;
                        lines.Add($"{name}:{prop.Name}:{string.Join(",", aliases)}:{marked}:{nullable}:{prop.IsRequired}");
                        if (sensitive && !marked) lines.Add($"{name}:{prop.Name}:lost-marker");
                    }
                }
            }
            lines.Sort(StringComparer.Ordinal);
            var literal = Microsoft.CodeAnalysis.CSharp.SymbolDisplay.FormatLiteral(string.Join("|", lines), true);
            output.AddSource("Probe.g.cs", $"internal static class Probe {{ public const string Metadata = {literal}; }}");
        });
    }
}
