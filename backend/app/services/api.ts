const API_BASE_URL = 'http://localhost:8000';

export const api = {
  async getCareers() {
    const res = await fetch(`${API_BASE_URL}/career/list`);
    return res.json();
  },

  async analyzeSkills(skills: any, currentJob?: string, targetJob?: string) {
    const res = await fetch(`${API_BASE_URL}/career/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ 
        skills, 
        current_job: currentJob, 
        target_job: targetJob 
      })
    });
    return res.json();
  }
};