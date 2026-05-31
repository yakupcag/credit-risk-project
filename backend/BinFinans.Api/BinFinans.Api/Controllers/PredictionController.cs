using BinFinans.Api.Models;
using BinFinans.Api.Services;
using Microsoft.AspNetCore.Mvc;

namespace BinFinans.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class PredictionController : ControllerBase
{
    private readonly IMlService _mlService;

    public PredictionController(IMlService mlService)
    {
        _mlService = mlService;
    }

    [HttpPost]
    public async Task<IActionResult> Predict([FromBody] PredictionRequest request)
    {
        var result = await _mlService.PredictAsync(request);

        if (result == null)
        {
            return BadRequest(new
            {
                message = "ML servisinden tahmin alınamadı."
            });
        }

        return Ok(result);
    }
}