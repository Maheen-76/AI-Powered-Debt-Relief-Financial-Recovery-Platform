import React, { useState, useEffect } from 'react';
import { api } from '../services/api';
import { Loan, DashboardSummary } from '../types';
import { Card } from '../components/common/Card';
import { Badge } from '../components/common/Badge';
import { StressGauge } from '../components/charts/StressGauge';
import {
  Activity,
  ShieldCheck,
  TrendingDown,
  TrendingUp,
  AlertTriangle,
  Flame,
  Zap,
  Snowflake,
  DollarSign,
  HeartPulse,
  Info
} from 'lucide-react';

export const FinancialHealth: React.FC = () => {
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [loans, setLoans] = useState<Loan[]>([]);
  const [strategyTab, setStrategyTab] = useState<'avalanche' | 'snowball'>('avalanche');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [sumRes, loansRes] = await Promise.all([
          api.dashboard.getSummary(),
          api.loans.getAll({ status: 'Active' }),
        ]);
        setSummary(sumRes.data);
        setLoans(loansRes.data);
      } catch (err) {
        console.error('Failed to load financial health data:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-8 w-8 animate-spin rounded-full border-4 border-teal-500 border-t-transparent" />
      </div>
    );
  }

  // Avalanche strategy: sort by interest rate descending
  const avalancheLoans = [...loans].sort((a, b) => (b.interest_rate || 0) - (a.interest_rate || 0));

  // Snowball strategy: sort by outstanding balance ascending
  const snowballLoans = [...loans].sort((a, b) => a.outstanding_balance - b.outstanding_balance);

  const displayedStrategyLoans = strategyTab === 'avalanche' ? avalancheLoans : snowballLoans;

  const runwayMonths =
    summary && summary.essential_expenses > 0
      ? (10000 / summary.essential_expenses) // approximate buffer
      : 0;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <div className="flex items-center gap-2 text-teal-700 text-xs font-bold tracking-wide uppercase mb-1">
          <HeartPulse className="h-4 w-4" />
          <span>Scenario 3: Portfolio Health & Debt Repayment Strategy</span>
        </div>
        <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900">
          Financial Health Diagnostics & Payoff Optimizer
        </h2>
        <p className="text-xs text-slate-500 mt-0.5">
          Benchmark your debt burden against regulatory guidelines, assess emergency liquidity runway, and contrast payoff strategies.
        </p>
      </div>

      {/* Stress & Ratios Grid */}
      {summary && (
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          <div className="lg:col-span-1">
            <StressGauge level={summary.stress_level} score={summary.stress_score} />
          </div>

          <Card className="lg:col-span-2">
            <h3 className="text-sm font-bold text-slate-900 mb-3 flex items-center gap-2">
              <Activity className="h-4 w-4 text-teal-600" />
              <span>Key Debt Burden Ratios vs Industry Thresholds</span>
            </h3>

            <div className="space-y-4 text-xs">
              {/* EMI-to-Income */}
              <div>
                <div className="flex justify-between items-center mb-1">
                  <span className="font-semibold text-slate-700">EMI-to-Income Ratio</span>
                  <span className="font-bold text-slate-900">{summary.emi_to_income_ratio}%</span>
                </div>
                <div className="w-full bg-slate-100 rounded-full h-2 overflow-hidden">
                  <div
                    className={`h-2 rounded-full ${
                      summary.emi_to_income_ratio > 50
                        ? 'bg-rose-500'
                        : summary.emi_to_income_ratio > 35
                        ? 'bg-amber-500'
                        : 'bg-emerald-500'
                    }`}
                    style={{ width: `${Math.min(100, summary.emi_to_income_ratio)}%` }}
                  />
                </div>
                <div className="flex justify-between text-[10px] text-slate-400 mt-1">
                  <span>Healthy: &lt;30%</span>
                  <span>Moderate: 30-40%</span>
                  <span>Critical Risk: &gt;50%</span>
                </div>
              </div>

              {/* Debt-to-Income */}
              <div>
                <div className="flex justify-between items-center mb-1">
                  <span className="font-semibold text-slate-700">Debt-to-Income (DTI) Service Ratio</span>
                  <span className="font-bold text-slate-900">{summary.debt_to_income_ratio}%</span>
                </div>
                <div className="w-full bg-slate-100 rounded-full h-2 overflow-hidden">
                  <div
                    className={`h-2 rounded-full ${
                      summary.debt_to_income_ratio > 43
                        ? 'bg-rose-500'
                        : summary.debt_to_income_ratio > 36
                        ? 'bg-amber-500'
                        : 'bg-emerald-500'
                    }`}
                    style={{ width: `${Math.min(100, summary.debt_to_income_ratio)}%` }}
                  />
                </div>
                <div className="flex justify-between text-[10px] text-slate-400 mt-1">
                  <span>Prime Approval: &lt;36%</span>
                  <span>Stretched: 36-43%</span>
                  <span>Severe Exposure: &gt;43%</span>
                </div>
              </div>
            </div>
          </Card>
        </div>
      )}

      {/* Strategic Payoff Comparator: Avalanche vs Snowball */}
      <Card
        title="Debt Repayment Prioritization Models"
        subtitle="Compare mathematical interest minimization vs psychological momentum"
        action={
          <div className="flex items-center gap-1 rounded-lg bg-slate-100 p-1">
            <button
              onClick={() => setStrategyTab('avalanche')}
              className={`flex items-center gap-1.5 rounded-md px-3 py-1 text-xs font-bold transition-all ${
                strategyTab === 'avalanche'
                  ? 'bg-white text-slate-900 shadow-xs'
                  : 'text-slate-500 hover:text-slate-800'
              }`}
            >
              <Zap className="h-3.5 w-3.5 text-amber-500" />
              <span>Avalanche (Highest Interest First)</span>
            </button>
            <button
              onClick={() => setStrategyTab('snowball')}
              className={`flex items-center gap-1.5 rounded-md px-3 py-1 text-xs font-bold transition-all ${
                strategyTab === 'snowball'
                  ? 'bg-white text-slate-900 shadow-xs'
                  : 'text-slate-500 hover:text-slate-800'
              }`}
            >
              <Snowflake className="h-3.5 w-3.5 text-sky-500" />
              <span>Snowball (Smallest Balance First)</span>
            </button>
          </div>
        }
      >
        <div className="mb-4 rounded-xl bg-slate-50 p-3.5 border border-slate-200 text-xs leading-relaxed text-slate-700">
          {strategyTab === 'avalanche' ? (
            <p>
              <strong>Debt Avalanche Method:</strong> Pay minimum installments on all debts, and direct any extra monthly surplus to the loan with the highest interest rate. Mathematically minimizes total interest paid across your portfolio.
            </p>
          ) : (
            <p>
              <strong>Debt Snowball Method:</strong> Pay minimum installments on all debts, and throw all extra cash at the smallest outstanding balance first. Eliminates entire loan accounts quickly, generating rapid psychological motivation.
            </p>
          )}
        </div>

        {displayedStrategyLoans.length === 0 ? (
          <div className="py-6 text-center text-xs text-slate-400">
            No active loan accounts available to sequence.
          </div>
        ) : (
          <div className="space-y-3">
            {displayedStrategyLoans.map((loan, idx) => (
              <div
                key={loan.id}
                className="flex items-center justify-between rounded-xl border border-slate-200 p-3.5 bg-white hover:bg-slate-50/70 transition-colors text-xs"
              >
                <div className="flex items-center gap-3">
                  <div className="flex h-7 w-7 items-center justify-center rounded-full bg-slate-900 text-white font-bold text-xs shrink-0">
                    #{idx + 1}
                  </div>
                  <div>
                    <h4 className="font-bold text-slate-900 text-sm">{loan.lender_name}</h4>
                    <span className="text-[11px] text-slate-500">{loan.loan_type} &bull; Ref: {loan.masked_account_reference}</span>
                  </div>
                </div>

                <div className="flex items-center gap-6 text-right">
                  <div>
                    <span className="text-[10px] text-slate-400 uppercase block font-semibold">Interest Rate</span>
                    <span className="font-bold text-amber-600">{loan.interest_rate || 0}% p.a.</span>
                  </div>
                  <div>
                    <span className="text-[10px] text-slate-400 uppercase block font-semibold">Outstanding</span>
                    <span className="font-black text-slate-900">${loan.outstanding_balance.toLocaleString()}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </Card>

      {/* Critical Consumer Protection Rules */}
      <div className="rounded-2xl border border-teal-200 bg-teal-50/40 p-5 shadow-xs text-xs space-y-2">
        <div className="flex items-center gap-2 font-bold text-teal-900 text-sm">
          <ShieldCheck className="h-4 w-4 text-teal-700" />
          <span>Borrower Best Practices & Legal Precautions</span>
        </div>
        <ul className="space-y-1.5 text-slate-700 pl-4 list-disc leading-relaxed">
          <li><strong>Never ignore lender communications:</strong> Early outreach demonstrates good faith and pauses automatic legal referral.</li>
          <li><strong>Verify agent authority:</strong> Before discussing settlements, confirm whether you are speaking with an authorized bank manager or a third-party recovery agency.</li>
          <li><strong>Insist on official written terms:</strong> Do not disburse any money based on verbal assurances over telephone calls.</li>
          <li><strong>Demand a No Dues Certificate (NDC):</strong> Following settlement execution, verify that an official closure certificate is provided within 30 to 45 days.</li>
        </ul>
      </div>
    </div>
  );
};
