using Azesp.Attributes;

internal sealed class Hidden : BaseProfile
{
    public new string Endpoint { get; init; } = "other";
}

internal sealed class CaseHidden : BaseProfile
{
    public string? ENDPOINT { get; set; }
}

internal class Gap : BaseProfile
{
    public override string? Token { get; init; }
}

internal sealed class Unmarked : Gap { }

internal sealed class Restored : Gap
{
    [Sensitive]
    public override string? Token { get; init; }
}

internal sealed class CanonicalCollision : BaseProfile
{
    public string? HOST { get; init; }
}

internal sealed class AliasCollision : BaseProfile
{
    [BindingAlias("SERVER")]
    public string? Extra { get; init; }
}

internal sealed class DuplicateAlias : BaseProfile
{
    [BindingAlias("extra1"), BindingAlias("Extra1")]
    public string? Extra { get; init; }
}

internal sealed class SelfCollision : BaseProfile
{
    [BindingAlias("EXTRA")]
    public string? Extra { get; init; }
}

internal sealed class InvalidAlias : BaseProfile
{
    [BindingAlias("bad|alias")]
    public string? Extra { get; init; }
}
