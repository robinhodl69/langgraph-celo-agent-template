// components/ChatBox.tsx
// ChatBox component: controlled input, message list, calls sendMessage()
import React, { useState } from 'react';
import { sendMessage } from '../api/agent';

interface Message {
  sender: 'user' | 'agent';
  text: string;
}

export default function ChatBox() {
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);

  const handleSend = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    const userMsg: Message = { sender: 'user', text: input };
    setMessages((msgs) => [...msgs, userMsg]);
    setLoading(true);
    try {
      const agentReply = await sendMessage(input);
      setMessages((msgs) => [...msgs, { sender: 'agent', text: agentReply }]);
    } catch (err) {
      setMessages((msgs) => [...msgs, { sender: 'agent', text: 'Error: Could not get response.' }]);
    }
    setInput('');
    setLoading(false);
  };

  return (
    <div className="max-w-xl mx-auto p-4 bg-white rounded shadow">
      <div className="mb-4 h-64 overflow-y-auto border p-2 bg-gray-50 rounded">
        {messages.map((msg, idx) => (
          <div key={idx} className={msg.sender === 'user' ? 'text-right' : 'text-left'}>
            <span className={msg.sender === 'user' ? 'text-blue-600' : 'text-green-600'}>
              {msg.sender === 'user' ? 'You: ' : 'Agent: '}
            </span>
            {msg.text}
          </div>
        ))}
        {loading && <div className="text-gray-400">Agent is typing...</div>}
      </div>
      <form onSubmit={handleSend} className="flex gap-2">
        <input
          type="text"
          className="flex-1 border rounded px-2 py-1"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type your message..."
          disabled={loading}
        />
        <button
          type="submit"
          className="bg-blue-500 text-white px-4 py-1 rounded"
          disabled={loading || !input.trim()}
        >
          Send
        </button>
      </form>
    </div>
  );
}
