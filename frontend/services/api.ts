const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export async function parsePrompt(prompt: string) {
  console.log('API: Parsing prompt at', `${API_BASE_URL}/parse-prompt`);
  const response = await fetch(`${API_BASE_URL}/parse-prompt`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ prompt }),
  });

  if (!response.ok) {
    const errorText = await response.text();
    console.error('Parse prompt failed:', response.status, errorText);
    throw new Error(`Failed to parse prompt: ${response.status} ${errorText}`);
  }

  return response.json();
}

export async function analyzeComplete(data: any) {
  console.log('API: Analyzing at', `${API_BASE_URL}/analyze`);
  console.log('API: Request data:', data);
  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const errorText = await response.text();
    console.error('Analysis failed:', response.status, errorText);
    throw new Error(`Analysis failed: ${response.status} ${errorText}`);
  }

  return response.json();
}

export async function healthCheck() {
  const response = await fetch(`http://localhost:8000/api/v1/health`);
  return response.json();
}
