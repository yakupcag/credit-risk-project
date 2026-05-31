using System.ComponentModel.DataAnnotations;

namespace BinFinans.Api.Models
{
    public class PredictionRequest
{
    [Range(18, 100, ErrorMessage = "Yaş 18 ile 100 arasında olmalıdır.")]
    public int Yas { get; set; }

    [Required(ErrorMessage = "Meslek alanı zorunludur.")]
    public string Meslek { get; set; } = string.Empty;

    [Required(ErrorMessage = "Gelir tipi alanı zorunludur.")]
    public string Gelir_Tipi { get; set; } = string.Empty;

    [Range(0, 1000000, ErrorMessage = "Kart limiti 0 ile 1.000.000 arasında olmalıdır.")]
    public decimal Kredi_Karti_Limiti_TL { get; set; }

    [Range(0, 100, ErrorMessage = "Limit kullanım oranı 0 ile 100 arasında olmalıdır.")]
    public decimal Limit_Kullanim_Orani { get; set; }

    [Range(0, 100, ErrorMessage = "Aylık ödeme yüzdesi 0 ile 100 arasında olmalıdır.")]
    public decimal Aylik_Odeme_Yuzdesi { get; set; }

    [Range(0, 365, ErrorMessage = "Gecikme gün sayısı 0 ile 365 arasında olmalıdır.")]
    public int Gecikme_Gun_Sayisi { get; set; }
    }
    
}
