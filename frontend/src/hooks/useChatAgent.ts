import { useState } from 'react';
import { sendMessage as apiSendMessage } from '../api/agent';

interface Message {
  sender: 'user' | 'agent';
  text: string;
}

export function useChatAgent() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async (message: string) => {
    if (!message.trim()) return;

    const userMsg: Message = { sender: 'user', text: message };
    setMessages((msgs) => [...msgs, userMsg]);
    setLoading(true);

    try {
      const agentReply = await apiSendMessage(message);
      setMessages((msgs) => [...msgs, { sender: 'agent', text: agentReply }]);
    } catch (err) {
      setMessages((msgs) => [...msgs, { sender: 'agent', text: 'Error: Could not get response.' }]);
    } finally {
      setLoading(false);
    }
  };

  return {
    messages,
    loading,
    sendMessage,
  };
}