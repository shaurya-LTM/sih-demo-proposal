const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export async function parsePrompt(prompt: string) {
  const response = await fetch(`${API_BASE_URL}/parse-prompt`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ prompt }),
  });

  if (!response.ok) {
    throw new Error('Failed to parse prompt');
  }

  return response.json();
}

export async function analyzeComplete(data: any) {
  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    throw new Error('Analysis failed');
  }

  return response.json();
}

export async function healthCheck() {
  const response = await fetch(`http://localhost:8000/api/v1/health`);
  return response.json();
}
