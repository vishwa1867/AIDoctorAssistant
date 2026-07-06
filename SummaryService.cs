using AIDoctorAssistant.API.Data;
using AIDoctorAssistant.API.Models;
using System.Text.Json;

namespace AIDoctorAssistant.API.Services
{
    public class SummaryService
    {
        private readonly AppDbContext _db;
        private readonly GroqService _groq;

        public SummaryService(AppDbContext db, GroqService groq)
        {
            _db = db;
            _groq = groq;
        }

        public async Task<Summary> GenerateAsync(Consultation consultation)
        {
            var transcript = string.Join("\n", consultation.Messages.Select(m => $"{m.Sender}: {m.Content}"));
            var raw = await _groq.GenerateSummaryAsync(transcript, consultation.PredictedDisease, consultation.Severity);

            var clean = raw.Replace("```json", "").Replace("```", "").Trim();
            var json = JsonSerializer.Deserialize<JsonElement>(clean);

            var summary = new Summary
            {
                ConsultationId = consultation.Id,
                DoctorSummary = json.GetProperty("doctor_summary").GetString() ?? "",
                PatientSummary = json.GetProperty("patient_summary").GetString() ?? "",
                GeneratedAt = DateTime.UtcNow
            };

            _db.Summaries.Add(summary);
            await _db.SaveChangesAsync();
            return summary;
        }
    }
}