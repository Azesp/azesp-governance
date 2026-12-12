using Azesp.Attributes;

internal class BaseProfile
{
    [BindingAlias("server"), BindingAlias("host")]
    public string Endpoint { get; init; } = "local";

    [BindingAlias("legacy"), Sensitive]
    public virtual string? Token { get; init; }
}

internal class Middle : BaseProfile
{
    [Sensitive, BindingAlias("middle")]
    public override string? Token { get; init; }
}

internal sealed class Profile : Middle
{
    [Sensitive, BindingAlias("key")]
    public override string? Token { get; init; }
    public required string? Label { get; init; }
    public int Timeout { get; init; } = 30;
    public string? Region { get; init; } = "default";
    public string? WriteOnly { set { } }
    public int PrivateRead { private get; set; }
    public static int Global { get; set; }
    public int ReadOnly => 0;
    public int PrivateWrite { get; private set; }
    public int this[int index] { get => index; set { } }
}
