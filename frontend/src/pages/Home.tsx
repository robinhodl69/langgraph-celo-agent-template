import { useState } from 'react';
import { ChatLayout } from '../components/templates/ChatLayout';
import { ChatWindow } from '../components/organisms/ChatWindow';
import { MessageInput } from '../components/molecules/MessageInput';
import { useChatAgent } from '../hooks/useChatAgent';

interface Message {
  id: string;
  author: string;
  text: string;
  isUser: boolean;
}

export const Home: React.FC = () => {
  const [inputValue, setInputValue] = useState('');
  const { messages: chatMessages, loading, sendMessage } = useChatAgent();

  // Convert useChatAgent messages to our Message interface
  const messages: Message[] = chatMessages.map((msg, index) => ({
    id: index.toString(),
    author: msg.sender === 'user' ? 'You' : 'Agent',
    text: msg.text,
    isUser: msg.sender === 'user'
  }));

  const handleSend = async () => {
    if (!inputValue.trim() || loading) return;

    await sendMessage(inputValue);
    setInputValue('');
  };

  return (
    <ChatLayout>
      <ChatWindow 
        messages={messages}
        inputValue={inputValue}
        onInputChange={setInputValue}
        onSend={handleSend}
        loading={loading}
      />
    </ChatLayout>
  );
};
