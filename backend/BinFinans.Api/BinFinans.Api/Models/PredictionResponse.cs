using System.Text.Json.Serialization;

namespace BinFinans.Api.Models;

public class PredictionResponse
{
    [JsonPropertyName("status")]
    public string Status { get; set; } = string.Empty;

    [JsonPropertyName("credit_score")]
    public double CreditScore { get; set; }

    [JsonPropertyName("risk_group")]
    public string RiskGroup { get; set; } = string.Empty;

    [JsonPropertyName("approval_probability")]
    public string ApprovalProbability { get; set; } = string.Empty;
}