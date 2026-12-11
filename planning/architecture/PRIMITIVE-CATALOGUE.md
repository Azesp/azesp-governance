# Candidate primitive catalogue
Not approved public API. IText: TextOf, TrimmedText, JoinedText, FormattedText; INumber<T>: NumberOf, RoundedNumber, BoundedNumber; IIdentifier: IdentifierOf, HierarchicalId, ValidatedId; IScalar<T>: ScalarOf, CachedScalar, LazyScalar. Avoid overlap between scalar and specialized contracts; validate need before adding. Number precision, overflow, culture and rounding explicit. Localization I/O separate async contract with cancellation, cache scope/version. IDs deterministic, segment validation, no PII, distinct DOM instance and translation keys. Search existing catalogue before proposing new type. Each approved entry records contract, package, semantics, lifetime, examples, tests, version and owner. No blanket implementation of candidate list.
## Illustrative C# (not compiled or approved)
```csharp
public interface IText { string Value(); }
public sealed class TextOf(string value) : IText
{
    public string Value() => value;
}
public sealed class TrimmedText(IText origin) : IText
{
    public string Value() => origin.Value().Trim();
}
```
Null policy and constructor validation must be specified before public API approval. Test empty/whitespace/Unicode and composition; use native Trim for one-off transformations.
