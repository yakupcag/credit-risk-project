using BinFinans.Api.Models;

namespace BinFinans.Api.Services
{
    public interface IMlService
    {
        Task<PredictionResponse?> PredictAsync(PredictionRequest request);
    }
}
