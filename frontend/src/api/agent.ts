// api/agent.ts
// Provides a function to send a message to the backend agent API

export async function sendMessage(msg: string): Promise<string> {
  const backendUrl = import.meta.env.VITE_BACKEND_URL;
  if (!backendUrl) {
    throw new Error('VITE_BACKEND_URL is not defined in your environment. Please check your .env file.');
  }
  // For debugging: log the backend URL
  // console.log('Using backend URL:', backendUrl);
  const response = await fetch(`${backendUrl}/chat`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message: msg }),
  });

  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }

  const data = await response.json();
  // Adjust this if your backend returns a different structure
  return data.response || '';
}
