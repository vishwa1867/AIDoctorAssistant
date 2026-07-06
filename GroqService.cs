using System.Text;
using System.Text.Json;

namespace AIDoctorAssistant.API.Services
{
    public class GroqService
    {
        private readonly HttpClient _httpClient;
        private const string GroqUrl = "https://api.groq.com/openai/v1/chat/completions";
        private const string ApiKey = "your_groq_api_key_here";

        public GroqService(HttpClient httpClient)
        {
            _httpClient = httpClient;
            _httpClient.DefaultRequestHeaders.Add("Authorization", $"Bearer {ApiKey}");
        }

        public async Task<string> GenerateSummaryAsync(string transcript, string disease, string severity)
        {
            var prompt = $@"You are a medical assistant. Based on this consultation:
Disease: {disease}
Severity: {severity}
Transcript: {transcript}

Generate two summaries in JSON format only:
{{
    ""doctor_summary"": ""clinical detailed summary"",
    ""patient_summary"": ""simple friendly summary for patient""
}}";

            var body = JsonSerializer.Serialize(new
            {
                model = "llama3-8b-8192",
                messages = new[] { new { role = "user", content = prompt } },
                temperature = 0.3
            });

            var content = new StringContent(body, Encoding.UTF8, "application/json");
            var response = await _httpClient.PostAsync(GroqUrl, content);
            var json = await response.Content.ReadAsStringAsync();
            var result = JsonSerializer.Deserialize<JsonElement>(json);
            return result.GetProperty("choices")[0].GetProperty("message").GetProperty("content").GetString() ?? "";
        }
    }
}