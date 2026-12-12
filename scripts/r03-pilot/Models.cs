using Azesp.Attributes;

internal class BaseProfile
{
    [BindingAlias("server"), BindingAlias("host")]
    public string Endpoint { get; init; } = "local";

    [BindingAlias("legacy"), Sensitive]
    public virtual string? Token { get; init; }
}

internal sealed class Profile : BaseProfile
{
    [Sensitive, BindingAlias("key")]
    public override string? Token { get; init; }
    public required string? Label { get; init; }
    public int Timeout { get; init; } = 30;
    public string? Region { get; init; } = "default";
}

internal sealed class Hidden : BaseProfile
{
    public new string Endpoint { get; init; } = "other";
}

internal sealed class Unmarked : BaseProfile
{
    public override string? Token { get; init; }
}
