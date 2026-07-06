using AIDoctorAssistant.API.Models;
using System.Text;
using System.Text.Json;

namespace AIDoctorAssistant.API.Services
{
    public class PythonBridgeService
    {
        private readonly HttpClient _httpClient;
        private readonly string _pythonUrl = "http://localhost:8000";

        public PythonBridgeService(HttpClient httpClient)
        {
            _httpClient = httpClient;
        }

        public async Task<PredictionResult?> PredictDiseaseAsync(List<string> symptoms)
        {
            var body = JsonSerializer.Serialize(new { symptoms });
            var content = new StringContent(body, Encoding.UTF8, "application/json");
            var response = await _httpClient.PostAsync($"{_pythonUrl}/predict", content);
            var json = await response.Content.ReadAsStringAsync();
            return JsonSerializer.Deserialize<PredictionResult>(json, new JsonSerializerOptions
            {
                PropertyNameCaseInsensitive = true
            });
        }

        public async Task<List<string>> GetSymptomsAsync()
        {
            var response = await _httpClient.GetAsync($"{_pythonUrl}/symptoms");
            var json = await response.Content.ReadAsStringAsync();
            var result = JsonSerializer.Deserialize<Dictionary<string, List<string>>>(json);
            return result?["symptoms"] ?? new List<string>();
        }

        public async Task<bool> IsHealthyAsync()
        {
            try
            {
                var response = await _httpClient.GetAsync($"{_pythonUrl}/health");
                return response.IsSuccessStatusCode;
            }
            catch
            {
                return false;
            }
        }
    }
}