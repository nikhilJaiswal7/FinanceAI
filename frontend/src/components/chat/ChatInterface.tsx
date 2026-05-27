'use client';

import React, { useEffect, useState, useRef } from 'react';
import { apiClient } from '@/lib/api-client';
import { Send, Loader, MessageCircle } from 'lucide-react';

export const ChatInterface = () => {
    const [messages, setMessages] = useState<any[]>([]);
    const [input, setInput] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const messagesEndRef = useRef<HTMLDivElement>(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    const handleSendMessage = async (e: React.FormEvent) => {
        e.preventDefault();

        if (!input.trim()) return;

        const userMessage = { role: 'user', content: input };
        setMessages([...messages, userMessage]);
        setInput('');
        setIsLoading(true);

        try {
            const response = await apiClient.sendMessage(input, messages);
            const assistantMessage = { role: 'assistant', content: response.response };
            setMessages((prev) => [...prev, assistantMessage]);
        } catch (error) {
            console.error('Failed to send message:', error);
            const errorMessage = { role: 'assistant', content: 'Sorry, I encountered an error. Please try again.' };
            setMessages((prev) => [...prev, errorMessage]);
        } finally {
            setIsLoading(false);
        }
    };

    const suggestedPrompts = [
        'What are my top spending categories?',
        'Analyze my budget status',
        'Find unusual transactions',
        'Check my subscriptions'
    ];

    return (
        <div className="flex flex-col h-full bg-gradient-to-b from-slate-800 to-slate-900 rounded-lg border border-slate-700 backdrop-blur overflow-hidden">
            {/* Header */}
            <div className="px-6 py-4 border-b border-slate-700 bg-slate-800/50">
                <div className="flex items-center gap-2">
                    <div className="p-2 rounded-lg bg-gradient-to-br from-blue-500 to-purple-600">
                        <MessageCircle className="w-5 h-5 text-white" />
                    </div>
                    <h3 className="text-lg font-bold text-white">Financial Advisor</h3>
                </div>
                <p className="text-xs text-gray-400 mt-1">Powered by AI</p>
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4">
                {messages.length === 0 ? (
                    <div className="flex flex-col items-center justify-center h-full text-center">
                        <div className="p-4 rounded-lg bg-blue-500/10 border border-blue-500/20 mb-4">
                            <MessageCircle className="w-8 h-8 text-blue-400 mx-auto" />
                        </div>
                        <p className="text-gray-300 font-semibold">Chat with your AI Financial Advisor</p>
                        <p className="text-gray-500 text-sm mt-1">Ask questions about your finances</p>
                        <div className="mt-6 grid grid-cols-1 gap-2 w-full">
                            {suggestedPrompts.map((prompt, idx) => (
                                <button
                                    key={idx}
                                    onClick={() => setInput(prompt)}
                                    className="text-left px-3 py-2 rounded-lg bg-slate-700/50 hover:bg-slate-700 border border-slate-600/50 hover:border-slate-600 text-gray-300 text-sm transition-all"
                                >
                                    {prompt}
                                </button>
                            ))}
                        </div>
                    </div>
                ) : (
                    <>
                        {messages.map((msg, idx) => (
                            <div
                                key={idx}
                                className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'} animate-fadeIn`}
                            >
                                <div
                                    className={`max-w-xs lg:max-w-sm px-4 py-3 rounded-lg ${msg.role === 'user'
                                        ? 'bg-gradient-to-r from-blue-600 to-blue-700 text-white rounded-br-none'
                                        : 'bg-slate-700/50 border border-slate-600 text-gray-100 rounded-bl-none'
                                        }`}
                                >
                                    <p className="text-sm leading-relaxed">{msg.content}</p>
                                </div>
                            </div>
                        ))}
                        {isLoading && (
                            <div className="flex justify-start">
                                <div className="bg-slate-700/50 border border-slate-600 text-gray-100 px-4 py-3 rounded-lg rounded-bl-none flex items-center gap-2">
                                    <Loader className="w-4 h-4 animate-spin text-blue-400" />
                                    <span className="text-sm">Thinking...</span>
                                </div>
                            </div>
                        )}
                        <div ref={messagesEndRef} />
                    </>
                )}
            </div>

            {/* Input */}
            <form onSubmit={handleSendMessage} className="border-t border-slate-700 p-4 bg-slate-800/50 flex gap-2">
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Ask about your finances..."
                    className="flex-1 bg-slate-700 border border-slate-600 rounded-lg px-4 py-2.5 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-sm transition-all"
                    disabled={isLoading}
                    autoFocus
                />
                <button
                    type="submit"
                    disabled={isLoading || !input.trim()}
                    className="px-4 py-2.5 bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 disabled:from-gray-600 disabled:to-gray-700 text-white rounded-lg font-medium flex items-center gap-2 transition-all text-sm"
                >
                    {isLoading ? (
                        <Loader className="w-4 h-4 animate-spin" />
                    ) : (
                        <Send className="w-4 h-4" />
                    )}
                    <span className="hidden sm:inline">Send</span>
                </button>
            </form>
        </div>
    );
};
