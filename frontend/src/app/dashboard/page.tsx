'use client';

import React, { useEffect, useState, useCallback } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/hooks/useAuth';
import { useTransactions } from '@/hooks/useTransactions';
import { StatCard, BudgetProgressCard, InsightCard, TransactionItem } from '@/components/dashboard/DashboardCards';
import { TrendChart, CategoryPieChart } from '@/components/dashboard/Charts';
import { ChatInterface } from '@/components/chat/ChatInterface';
import Button from '@/components/ui/Button';
import { ThemeToggle } from '@/components/ui/ThemeToggle';
import { 
    LogOut, Menu, X, Home, TrendingUp, AlertCircle, 
    Wallet, Plus, Search, Filter, RefreshCw, Eye, EyeOff 
} from 'lucide-react';
import { mockTransactions, mockBudgets, mockInsights } from '@/utils/mockData';

export default function DashboardPage() {
    const router = useRouter();
    const { user, logout } = useAuth();
    const { transactions, fetchTransactions } = useTransactions();
    
    const [analytics, setAnalytics] = useState<any>(null);
    const [isLoading, setIsLoading] = useState(true);
    const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
    const [activeTab, setActiveTab] = useState('overview');
    const [isDemoMode, setIsDemoMode] = useState(false);
    const [searchTerm, setSearchTerm] = useState('');
    const [isRefreshing, setIsRefreshing] = useState(false);

    const calculateAnalytics = useCallback((data: any[]) => {
        if (!data || data.length === 0) return null;

        const totalSpending = data.reduce((sum: number, tx: any) => sum + tx.amount, 0);
        const anomalies = data.filter((tx: any) => tx.is_anomaly).length;
        const subscriptions = data.filter((tx: any) => tx.is_subscription);
        const subscriptionTotal = subscriptions.reduce((sum: number, tx: any) => sum + tx.amount, 0);

        // Group by category
        const byCategory: any = {};
        data.forEach((tx: any) => {
            if (!byCategory[tx.category]) {
                byCategory[tx.category] = 0;
            }
            byCategory[tx.category] += tx.amount;
        });

        // Format for charts
        const categoryData = Object.entries(byCategory).map(([category, amount]) => ({
            name: category.charAt(0).toUpperCase() + category.slice(1),
            value: amount,
            category: category
        }));

        // Group by date for trends
        const byDate: any = {};
        data.slice(0, 30).forEach((tx: any) => {
            const date = new Date(tx.transaction_date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
            if (!byDate[date]) {
                byDate[date] = 0;
            }
            byDate[date] += tx.amount;
        });

        const trendData = Object.entries(byDate).map(([date, amount]) => ({
            date,
            amount
        })).sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime());

        return {
            totalSpending: totalSpending.toFixed(2),
            anomalies,
            subscriptions: subscriptionTotal.toFixed(2),
            categories: byCategory,
            categoryData,
            trendData,
            lastTransactions: data.slice(0, 10),
            allTransactions: data
        };
    }, []);

    useEffect(() => {
        const dataToUse = isDemoMode ? mockTransactions : transactions;
        const result = calculateAnalytics(dataToUse);
        setAnalytics(result);
        setIsLoading(false);
    }, [transactions, isDemoMode, calculateAnalytics]);

    useEffect(() => {
        if (!user && !isDemoMode) {
            router.push('/login');
            return;
        }

        const loadData = async () => {
            try {
                await fetchTransactions();
            } catch (error) {
                console.error('Failed to load data:', error);
                // Auto-enable demo mode if backend fails
                setIsDemoMode(true);
            }
        };

        loadData();
    }, [user, router, fetchTransactions, isDemoMode]);

    const handleRefresh = async () => {
        setIsRefreshing(true);
        await fetchTransactions();
        setTimeout(() => setIsRefreshing(false), 1000);
    };

    if (isLoading) {
        return (
            <div className="min-h-screen bg-[#0f172a] flex items-center justify-center">
                <div className="text-center">
                    <div className="relative w-20 h-20 mx-auto mb-6">
                        <div className="absolute inset-0 rounded-full border-4 border-blue-500/20 border-t-blue-500 animate-spin"></div>
                        <div className="absolute inset-2 rounded-full border-4 border-purple-500/20 border-t-purple-500 animate-spin-slow"></div>
                    </div>
                    <p className="text-slate-400 font-medium animate-pulse tracking-wide uppercase text-xs">Synchronizing Financial Data</p>
                </div>
            </div>
        );
    }

    const filteredTransactions = analytics?.allTransactions?.filter((tx: any) => 
        tx.merchant?.toLowerCase().includes(searchTerm.toLowerCase()) || 
        tx.description?.toLowerCase().includes(searchTerm.toLowerCase()) ||
        tx.category?.toLowerCase().includes(searchTerm.toLowerCase())
    ) || [];

    return (
        <div className="min-h-screen bg-[#0f172a] text-slate-200 selection:bg-blue-500/30">
            {/* Sidebar Navigation */}
            <aside className={`fixed inset-y-0 left-0 w-72 bg-slate-900/50 backdrop-blur-xl border-r border-slate-800/50 transform transition-all duration-500 cubic-bezier(0.4, 0, 0.2, 1) z-50 lg:translate-x-0 ${isMobileMenuOpen ? 'translate-x-0' : '-translate-x-full shadow-none'}`}>
                <div className="p-8">
                    <div className="flex items-center gap-3 mb-10">
                        <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-blue-500 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
                            <Wallet className="text-white w-6 h-6" />
                        </div>
                        <h1 className="text-2xl font-black tracking-tighter text-white">
                            Finance<span className="text-blue-500">AI</span>
                        </h1>
                    </div>

                    <nav className="space-y-1.5">
                        <NavItem icon={Home} label="Overview" active={activeTab === 'overview'} onClick={() => { setActiveTab('overview'); setIsMobileMenuOpen(false); }} />
                        <NavItem icon={TrendingUp} label="Analytics" active={activeTab === 'analytics'} onClick={() => { setActiveTab('analytics'); setIsMobileMenuOpen(false); }} />
                        <NavItem icon={Wallet} label="Budgets" active={activeTab === 'budgets'} onClick={() => { setActiveTab('budgets'); setIsMobileMenuOpen(false); }} />
                        <NavItem icon={AlertCircle} label="Risk Alerts" active={activeTab === 'alerts'} onClick={() => { setActiveTab('alerts'); setIsMobileMenuOpen(false); }} />
                    </nav>
                </div>

                <div className="absolute bottom-0 left-0 right-0 p-8">
                    <div className="p-4 rounded-2xl bg-slate-800/40 border border-slate-700/50 mb-6 group transition-all hover:bg-slate-800/60">
                        <div className="flex items-center gap-3">
                            <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-400 to-indigo-600 flex items-center justify-center shadow-md">
                                <span className="text-white font-black text-xl">{user?.username?.[0]?.toUpperCase() || 'D'}</span>
                            </div>
                            <div className="min-w-0">
                                <p className="text-sm font-bold text-white truncate">{user?.full_name || user?.username || 'Demo User'}</p>
                                <p className="text-[10px] text-slate-500 font-bold uppercase tracking-widest truncate">{isDemoMode ? 'Preview Mode' : 'Premium Account'}</p>
                            </div>
                        </div>
                    </div>
                    <button 
                        onClick={logout} 
                        className="w-full py-3 rounded-xl flex items-center justify-center gap-2 text-rose-400 hover:bg-rose-500/10 transition-all font-bold text-xs uppercase tracking-widest border border-transparent hover:border-rose-500/20"
                    >
                        <LogOut className="w-4 h-4" />
                        Sign Out
                    </button>
                </div>
            </aside>

            {/* Main Content Area */}
            <main className="lg:ml-72 min-h-screen transition-all duration-300">
                {/* Modern Header */}
                <header className="sticky top-0 z-40 bg-[#0f172a]/80 backdrop-blur-md border-b border-slate-800/50 px-6 py-4">
                    <div className="max-w-7xl mx-auto flex items-center justify-between">
                        <div className="flex items-center gap-4">
                            <button className="lg:hidden p-2 text-slate-400 hover:text-white" onClick={() => setIsMobileMenuOpen(true)}>
                                <Menu className="w-6 h-6" />
                            </button>
                            <h2 className="text-xl font-black text-white tracking-tight hidden lg:block uppercase text-sm tracking-[0.2em] opacity-50">
                                {activeTab}
                            </h2>
                        </div>

                        <div className="flex items-center gap-3">
                            <button 
                                onClick={() => setIsDemoMode(!isDemoMode)}
                                className={`flex items-center gap-2 px-4 py-2 rounded-full text-[10px] font-black uppercase tracking-widest transition-all ${isDemoMode ? 'bg-amber-500/10 text-amber-500 border border-amber-500/20' : 'bg-slate-800 text-slate-400 border border-slate-700'}`}
                            >
                                {isDemoMode ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                                {isDemoMode ? 'Live Mode' : 'Demo Mode'}
                            </button>
                            <button 
                                onClick={handleRefresh}
                                className={`p-2.5 rounded-xl bg-slate-800 border border-slate-700 text-slate-400 hover:text-white transition-all ${isRefreshing ? 'animate-spin' : ''}`}
                            >
                                <RefreshCw className="w-4 h-4" />
                            </button>
                            <ThemeToggle />
                            <button className="hidden sm:flex items-center gap-2 px-5 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-xl font-bold text-xs uppercase tracking-widest shadow-lg shadow-blue-600/20 transition-all active:scale-95">
                                <Plus className="w-4 h-4" />
                                Add Entry
                            </button>
                        </div>
                    </div>
                </header>

                <div className="p-6 lg:p-10 max-w-7xl mx-auto">
                    {activeTab === 'overview' && (
                        <div className="space-y-10 animate-in fade-in slide-in-from-bottom-4 duration-700">
                            {/* Stats Grid */}
                            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
                                <StatCard title="Monthly Spending" value={`$${analytics?.totalSpending || '0.00'}`} subtext="Total across all accounts" trend={-12} />
                                <StatCard title="Budget Health" value="74%" subtext="Average utilization" icon={TrendingUp} />
                                <StatCard title="AI Anomalies" value={analytics?.anomalies || 0} subtext="Requires your review" icon={AlertCircle} trend={5} />
                                <StatCard title="Active Subscriptions" value={`$${analytics?.subscriptions || '0.00'}`} subtext="Automatic monthly billing" />
                            </div>

                            {/* Main Analysis Section */}
                            <div className="grid grid-cols-1 xl:grid-cols-12 gap-10">
                                <div className="xl:col-span-8 space-y-10">
                                    {/* Charts */}
                                    <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                                        <div className="bg-slate-900/40 border border-slate-800/50 rounded-3xl p-8 backdrop-blur-sm">
                                            <div className="flex items-center justify-between mb-8">
                                                <h3 className="text-sm font-black uppercase tracking-widest text-slate-500">Spending Trends</h3>
                                                <span className="text-[10px] font-bold text-emerald-400 bg-emerald-400/10 px-2 py-1 rounded">Daily</span>
                                            </div>
                                            <TrendChart data={analytics?.trendData || []} />
                                        </div>
                                        <div className="bg-slate-900/40 border border-slate-800/50 rounded-3xl p-8 backdrop-blur-sm">
                                            <div className="flex items-center justify-between mb-8">
                                                <h3 className="text-sm font-black uppercase tracking-widest text-slate-500">Distribution</h3>
                                                <Filter className="w-4 h-4 text-slate-600 cursor-pointer hover:text-white" />
                                            </div>
                                            <CategoryPieChart data={analytics?.categoryData || []} />
                                        </div>
                                    </div>

                                    {/* Transactions List */}
                                    <div className="bg-slate-900/40 border border-slate-800/50 rounded-3xl p-8 backdrop-blur-sm">
                                        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8">
                                            <h3 className="text-sm font-black uppercase tracking-widest text-slate-500">Recent Transactions</h3>
                                            <div className="relative">
                                                <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-500" />
                                                <input 
                                                    type="text" 
                                                    placeholder="Search records..." 
                                                    value={searchTerm}
                                                    onChange={(e) => setSearchTerm(e.target.value)}
                                                    className="bg-slate-800/50 border border-slate-700/50 rounded-xl pl-10 pr-4 py-2 text-xs focus:outline-none focus:border-blue-500/50 w-full sm:w-64 transition-all"
                                                />
                                            </div>
                                        </div>
                                        <div className="space-y-1">
                                            {filteredTransactions.length > 0 ? (
                                                filteredTransactions.slice(0, 10).map((tx: any) => (
                                                    <TransactionItem key={tx.id} transaction={tx} />
                                                ))
                                            ) : (
                                                <div className="py-20 text-center">
                                                    <p className="text-slate-500 text-sm italic">No records matching your search</p>
                                                </div>
                                            )}
                                        </div>
                                        <button className="w-full mt-6 py-4 rounded-2xl border border-dashed border-slate-700 text-slate-500 text-xs font-bold uppercase tracking-widest hover:border-slate-500 hover:text-slate-300 transition-all">
                                            View Comprehensive History
                                        </button>
                                    </div>
                                </div>

                                {/* Sidebar Assistant */}
                                <div className="xl:col-span-4 space-y-10">
                                    <div className="bg-slate-900/60 border border-slate-800/50 rounded-3xl overflow-hidden shadow-2xl flex flex-col h-[600px] xl:sticky xl:top-32">
                                        <div className="p-6 bg-gradient-to-r from-blue-600 to-indigo-700 flex items-center justify-between">
                                            <div className="flex items-center gap-3">
                                                <div className="w-8 h-8 rounded-lg bg-white/20 backdrop-blur flex items-center justify-center">
                                                    <RefreshCw className="w-4 h-4 text-white animate-pulse" />
                                                </div>
                                                <h3 className="text-white font-black text-xs uppercase tracking-widest">AI Financial Advisor</h3>
                                            </div>
                                            <span className="flex h-2 w-2 rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]"></span>
                                        </div>
                                        <div className="flex-1 overflow-hidden">
                                            <ChatInterface />
                                        </div>
                                    </div>

                                    <div className="space-y-6">
                                        <h3 className="text-sm font-black uppercase tracking-widest text-slate-500 px-2">AI Insights</h3>
                                        {(isDemoMode ? mockInsights : []).map((insight, idx) => (
                                            <InsightCard key={idx} {...insight} />
                                        ))}
                                    </div>
                                </div>
                            </div>
                        </div>
                    )}

                    {activeTab === 'budgets' && (
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 animate-in fade-in zoom-in-95 duration-500">
                            {(isDemoMode ? mockBudgets : []).map((budget: any) => (
                                <BudgetProgressCard
                                    key={budget.category}
                                    category={budget.category}
                                    spent={budget.spent}
                                    limit={budget.limit}
                                />
                            ))}
                        </div>
                    )}
                </div>
            </main>

            {/* Mobile Navigation Drawer Overlay */}
            {isMobileMenuOpen && (
                <div className="fixed inset-0 bg-slate-950/80 backdrop-blur-sm z-[45] lg:hidden animate-in fade-in" onClick={() => setIsMobileMenuOpen(false)} />
            )}
        </div>
    );
}

const NavItem = ({ icon: Icon, label, active, onClick }: any) => (
    <button
        onClick={onClick}
        className={`w-full flex items-center gap-4 px-6 py-4 rounded-2xl transition-all duration-300 group ${active
                ? 'bg-blue-600 text-white shadow-lg shadow-blue-600/20'
                : 'text-slate-400 hover:text-white hover:bg-slate-800/50'
            }`}
    >
        <div className={`p-1.5 rounded-lg transition-all ${active ? 'bg-white/20' : 'bg-slate-800 group-hover:bg-slate-700'}`}>
            <Icon className="w-5 h-5" />
        </div>
        <span className={`text-sm font-bold tracking-tight ${active ? 'opacity-100' : 'opacity-70 group-hover:opacity-100'}`}>{label}</span>
        {active && <div className="ml-auto w-1.5 h-1.5 rounded-full bg-white shadow-[0_0_8px_white]"></div>}
    </button>
);
