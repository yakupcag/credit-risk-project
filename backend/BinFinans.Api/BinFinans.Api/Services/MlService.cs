using System.Net.Http.Json;
using BinFinans.Api.Models;

namespace BinFinans.Api.Services;

public class MlService : IMlService
{
    private readonly HttpClient _httpClient;

    public MlService(HttpClient httpClient)
    {
        _httpClient = httpClient;
    }

    public async Task<PredictionResponse?> PredictAsync(PredictionRequest request)
    {
        var response = await _httpClient.PostAsJsonAsync("/predict", request);

        if (!response.IsSuccessStatusCode)
        {
            return null;
        }

        return await response.Content.ReadFromJsonAsync<PredictionResponse>();
    }
}