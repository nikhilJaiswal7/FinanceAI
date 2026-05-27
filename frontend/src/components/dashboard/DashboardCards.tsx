'use client';

import React from 'react';
import { AlertCircle, TrendingUp, AlertTriangle, TrendingDown, DollarSign, Calendar, Tag, CreditCard } from 'lucide-react';

export const StatCard = ({ title, value, subtext, icon: Icon, trend }: any) => (
    <div className="group bg-slate-800/40 backdrop-blur-md border border-slate-700/50 rounded-2xl p-6 hover:bg-slate-800/60 transition-all duration-300 hover:border-blue-500/30 hover:shadow-lg hover:shadow-blue-500/10">
        <div className="flex items-start justify-between">
            <div className="flex-1">
                <p className="text-slate-400 text-sm font-medium tracking-wide uppercase">{title}</p>
                <p className="text-3xl font-bold text-white mt-2 group-hover:text-blue-400 transition-colors">{value}</p>
                {subtext && <p className="text-slate-500 text-xs mt-1 font-medium">{subtext}</p>}
            </div>
            <div className="p-3 rounded-xl bg-slate-700/50 group-hover:bg-blue-500/10 transition-colors">
                {Icon ? <Icon className="w-6 h-6 text-slate-400 group-hover:text-blue-400" /> : <DollarSign className="w-6 h-6 text-slate-400 group-hover:text-blue-400" />}
            </div>
        </div>
        {trend !== undefined && (
            <div className={`mt-4 flex items-center gap-1.5 text-sm font-semibold ${trend > 0 ? 'text-rose-400' : 'text-emerald-400'}`}>
                <div className={`p-1 rounded-full ${trend > 0 ? 'bg-rose-500/10' : 'bg-emerald-500/10'}`}>
                    {trend > 0 ? <TrendingUp className="w-3.5 h-3.5" /> : <TrendingDown className="w-3.5 h-3.5" />}
                </div>
                <span>{trend > 0 ? '+' : ''}{trend}%</span>
                <span className="text-slate-500 font-normal">vs last month</span>
            </div>
        )}
    </div>
);

export const BudgetProgressCard = ({ category, spent, limit }: any) => {
    const percentage = (spent / limit) * 100;
    const isWarning = percentage >= 80;
    const isCritical = percentage >= 100;

    const getProgressColor = () => {
        if (isCritical) return 'from-rose-500 to-orange-600';
        if (isWarning) return 'from-amber-400 to-orange-500';
        return 'from-blue-500 to-indigo-600';
    };

    return (
        <div className="bg-slate-800/40 backdrop-blur-md border border-slate-700/50 rounded-2xl p-6 hover:bg-slate-800/60 transition-all duration-300">
            <div className="flex items-center justify-between mb-5">
                <div className="flex items-center gap-3">
                    <div className={`p-2 rounded-lg bg-slate-700/50`}>
                        <Tag className="w-4 h-4 text-slate-300" />
                    </div>
                    <h3 className="font-bold text-white tracking-tight capitalize">{category}</h3>
                </div>
                <div className="flex items-center gap-2">
                    {isCritical && <AlertCircle className="w-5 h-5 text-rose-500 animate-pulse" />}
                    {isWarning && !isCritical && <AlertTriangle className="w-5 h-5 text-amber-500" />}
                    <span className="text-xs font-bold text-slate-400 px-2 py-1 bg-slate-700/50 rounded-md">
                        {percentage.toFixed(0)}%
                    </span>
                </div>
            </div>
            
            <div className="mb-4 flex justify-between items-baseline">
                <div>
                    <span className="text-2xl font-bold text-white">${spent.toLocaleString()}</span>
                    <span className="text-slate-500 text-sm ml-1">of ${limit.toLocaleString()}</span>
                </div>
            </div>

            <div className="w-full bg-slate-700/30 rounded-full h-2.5 overflow-hidden">
                <div
                    className={`h-2.5 rounded-full transition-all duration-1000 ease-out bg-gradient-to-r ${getProgressColor()}`}
                    style={{ width: `${Math.min(percentage, 100)}%` }}
                />
            </div>
            
            <div className="mt-4 flex justify-between items-center text-xs">
                <span className="text-slate-400">Remaining: <span className="text-emerald-400 font-bold">${Math.max(0, limit - spent).toLocaleString()}</span></span>
                <span className={`${isCritical ? 'text-rose-400' : isWarning ? 'text-amber-400' : 'text-blue-400'} font-medium`}>
                    {isCritical ? 'Over Budget' : isWarning ? 'Near Limit' : 'On Track'}
                </span>
            </div>
        </div>
    );
};

export const InsightCard = ({ title, description, severity, action }: any) => {
    const severityStyles: any = {
        info: {
            border: 'border-blue-500/30',
            bg: 'bg-blue-500/5',
            icon: 'text-blue-400',
            glow: 'shadow-blue-500/5',
            iconBg: 'bg-blue-500/10'
        },
        warning: {
            border: 'border-amber-500/30',
            bg: 'bg-amber-500/5',
            icon: 'text-amber-400',
            glow: 'shadow-amber-500/5',
            iconBg: 'bg-amber-500/10'
        },
        critical: {
            border: 'border-rose-500/30',
            bg: 'bg-rose-500/5',
            icon: 'text-rose-400',
            glow: 'shadow-rose-500/5',
            iconBg: 'bg-rose-500/10'
        },
    };

    const style = severityStyles[severity] || severityStyles.info;

    return (
        <div className={`border border-slate-700/50 ${style.bg} ${style.glow} p-5 rounded-2xl hover:bg-opacity-10 transition-all group cursor-default`}>
            <div className="flex gap-4">
                <div className={`p-2.5 rounded-xl ${style.iconBg} h-fit`}>
                    <AlertCircle className={`w-5 h-5 ${style.icon}`} />
                </div>
                <div className="flex-1">
                    <p className="font-bold text-white text-sm group-hover:text-blue-400 transition-colors">
                        {title}
                    </p>
                    <p className="text-sm text-slate-400 mt-1.5 leading-relaxed">{description}</p>
                    {action && (
                        <button className="mt-3 text-xs font-bold text-blue-400 hover:text-blue-300 transition-colors uppercase tracking-widest flex items-center gap-1">
                            {action}
                            <TrendingUp className="w-3 h-3" />
                        </button>
                    )}
                </div>
            </div>
        </div>
    );
};

export const TransactionItem = ({ transaction }: any) => {
    const getCategoryIcon = () => {
        const colors: any = {
            food: 'bg-orange-500/10 text-orange-500',
            transport: 'bg-blue-500/10 text-blue-500',
            utilities: 'bg-purple-500/10 text-purple-500',
            entertainment: 'bg-pink-500/10 text-pink-500',
            shopping: 'bg-indigo-500/10 text-indigo-500',
            health: 'bg-emerald-500/10 text-emerald-500',
            subscriptions: 'bg-violet-500/10 text-violet-500',
            housing: 'bg-slate-500/10 text-slate-400',
        };
        return colors[transaction.category] || 'bg-slate-500/10 text-slate-400';
    };

    const date = new Date(transaction.transaction_date).toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric'
    });

    return (
        <div className="group flex items-center justify-between p-3 rounded-xl hover:bg-slate-700/20 transition-all duration-200 cursor-default">
            <div className="flex items-center gap-4 flex-1 min-w-0">
                <div className={`w-12 h-12 rounded-xl ${getCategoryIcon()} flex items-center justify-center font-bold text-lg border border-white/5`}>
                    {transaction.category.charAt(0).toUpperCase()}
                </div>
                <div className="min-w-0">
                    <p className="font-bold text-white truncate group-hover:text-blue-400 transition-colors">
                        {transaction.merchant || transaction.description}
                    </p>
                    <div className="flex items-center gap-2 mt-0.5">
                        <span className="text-[10px] uppercase font-bold tracking-wider text-slate-500 bg-slate-700/50 px-1.5 py-0.5 rounded">
                            {transaction.category}
                        </span>
                        <span className="text-[10px] font-medium text-slate-500 flex items-center gap-1">
                            <Calendar className="w-3 h-3" />
                            {date}
                        </span>
                    </div>
                </div>
            </div>
            <div className="text-right ml-4">
                <div className="flex items-center justify-end gap-1.5">
                    {transaction.is_anomaly && (
                        <div className="relative group/tooltip">
                            <AlertCircle className="w-4 h-4 text-rose-500" />
                            <div className="absolute bottom-full right-0 mb-2 hidden group-hover/tooltip:block bg-slate-800 text-white text-[10px] p-2 rounded shadow-xl border border-slate-700 w-32 z-10">
                                AI detected unusual spending pattern
                            </div>
                        </div>
                    )}
                    <p className={`text-lg font-black tracking-tight ${transaction.is_anomaly ? 'text-rose-500' : 'text-white'}`}>
                        ${transaction.amount.toFixed(2)}
                    </p>
                </div>
                {transaction.is_subscription && (
                    <span className="text-[10px] text-blue-400 font-bold uppercase tracking-tighter flex items-center justify-end gap-1">
                        <CreditCard className="w-3 h-3" />
                        Subscription
                    </span>
                )}
            </div>
        </div>
    );
};
