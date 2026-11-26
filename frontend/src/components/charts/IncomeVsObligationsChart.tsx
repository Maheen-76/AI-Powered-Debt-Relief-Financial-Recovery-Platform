import React from 'react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Cell
} from 'recharts';

interface IncomeVsObligationsProps {
  data: {
    income: number;
    essential_expenses: number;
    monthly_emi: number;
    monthly_surplus: number;
  };
}

export const IncomeVsObligationsChart: React.FC<IncomeVsObligationsProps> = ({ data }) => {
  const chartData = [
    { name: 'Monthly Income', amount: data.income, fill: '#0d9488' },
    { name: 'Essential Living', amount: data.essential_expenses, fill: '#64748b' },
    { name: 'Debt EMIs', amount: data.monthly_emi, fill: '#f59e0b' },
    {
      name: 'Net Cash Flow',
      amount: data.monthly_surplus,
      fill: data.monthly_surplus >= 0 ? '#10b981' : '#ef4444',
    },
  ];

  return (
    <div className="h-64 w-full">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={chartData} margin={{ top: 10, right: 10, left: 0, bottom: 25 }}>
          <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
          <XAxis
            dataKey="name"
            tick={{ fontSize: 11, fill: '#64748b' }}
            interval={0}
            angle={-15}
            textAnchor="end"
          />
          <YAxis tick={{ fontSize: 11, fill: '#64748b' }} tickFormatter={(val) => `$${val}`} />
          <Tooltip
            formatter={(value: any) => [`$${Number(value).toLocaleString()}`, 'Amount']}
            contentStyle={{ backgroundColor: '#0f172a', borderColor: '#1e293b', borderRadius: '8px', color: '#fff', fontSize: '12px' }}
          />
          <Bar dataKey="amount" radius={[6, 6, 0, 0]}>
            {chartData.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={entry.fill} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};
