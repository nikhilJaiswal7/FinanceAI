'use client';

import { useRouter } from 'next/navigation';
import { useEffect } from 'react';
import Button from '@/components/ui/Button';

export default function Home() {
    const router = useRouter();

    useEffect(() => {
        const token = localStorage.getItem('access_token');
        if (token) {
            router.push('/dashboard');
        }
    }, [router]);

    return (
        <div className="min-h-screen bg-gradient-to-br from-blue-500 via-purple-600 to-pink-500 flex items-center justify-center p-4">
            <div className="text-center text-white max-w-2xl mx-auto">
                <h1 className="text-5xl font-bold mb-6">AI Finance Agent</h1>
                <p className="text-xl mb-8 text-gray-100">
                    Your personal AI-powered financial advisor. Track expenses, manage budgets, detect fraud, and get personalized financial insights.
                </p>

                <div className="space-y-4 mb-12">
                    <div className="flex items-center justify-center gap-3">
                        <div className="w-8 h-8 bg-white/20 rounded-full flex items-center justify-center">✓</div>
                        <span>AI-powered expense categorization</span>
                    </div>
                    <div className="flex items-center justify-center gap-3">
                        <div className="w-8 h-8 bg-white/20 rounded-full flex items-center justify-center">✓</div>
                        <span>Smart budget tracking and alerts</span>
                    </div>
                    <div className="flex items-center justify-center gap-3">
                        <div className="w-8 h-8 bg-white/20 rounded-full flex items-center justify-center">✓</div>
                        <span>Fraud detection and anomaly alerts</span>
                    </div>
                    <div className="flex items-center justify-center gap-3">
                        <div className="w-8 h-8 bg-white/20 rounded-full flex items-center justify-center">✓</div>
                        <span>Conversational AI assistant</span>
                    </div>
                </div>

                <div className="flex gap-4 justify-center">
                    <Button
                        size="lg"
                        className="bg-white text-primary hover:bg-gray-100"
                        onClick={() => router.push('/login')}
                    >
                        Sign In
                    </Button>
                    <Button
                        size="lg"
                        variant="outline"
                        className="border-white text-white hover:bg-white/20"
                        onClick={() => router.push('/register')}
                    >
                        Create Account
                    </Button>
                </div>
            </div>
        </div>
    );
}
