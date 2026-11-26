import React from 'react';
import { ShieldCheck, AlertCircle, AlertTriangle, Flame } from 'lucide-react';

interface StressGaugeProps {
  level: 'Low' | 'Moderate' | 'High' | 'Critical';
  score: number;
}

export const StressGauge: React.FC<StressGaugeProps> = ({ level, score }) => {
  const getLevelDetails = () => {
    switch (level) {
      case 'Low':
        return {
          color: 'text-emerald-700 bg-emerald-50 border-emerald-200',
          barColor: 'bg-emerald-500',
          icon: ShieldCheck,
          label: 'Low Financial Stress',
          desc: 'Manageable debt service with stable cash surplus.',
        };
      case 'Moderate':
        return {
          color: 'text-sky-700 bg-sky-50 border-sky-200',
          barColor: 'bg-sky-500',
          icon: AlertCircle,
          label: 'Moderate Financial Stress',
          desc: 'Tight cash surplus; proactive restructuring advised.',
        };
      case 'High':
        return {
          color: 'text-amber-700 bg-amber-50 border-amber-200',
          barColor: 'bg-amber-500',
          icon: AlertTriangle,
          label: 'High Financial Stress',
          desc: 'Heavy EMI burden; high risk of ongoing delinquency.',
        };
      case 'Critical':
      default:
        return {
          color: 'text-rose-700 bg-rose-50 border-rose-200',
          barColor: 'bg-rose-500',
          icon: Flame,
          label: 'Critical Distress',
          desc: 'Immediate hardship forbearance or aggressive settlement required.',
        };
    }
  };

  const details = getLevelDetails();
  const Icon = details.icon;

  return (
    <div className={`rounded-xl border p-4 ${details.color}`}>
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center gap-2">
          <Icon className="h-5 w-5 shrink-0" />
          <span className="text-sm font-bold">{details.label}</span>
        </div>
        <span className="text-xs font-black tracking-wider px-2 py-0.5 rounded-full bg-white/80 border border-current">
          Score: {score}/100
        </span>
      </div>

      <div className="w-full bg-slate-200/80 rounded-full h-2 mb-2 overflow-hidden">
        <div
          className={`h-2 rounded-full transition-all duration-500 ${details.barColor}`}
          style={{ width: `${Math.max(5, Math.min(100, score))}%` }}
        />
      </div>

      <p className="text-xs opacity-90 leading-tight">{details.desc}</p>
    </div>
  );
};
