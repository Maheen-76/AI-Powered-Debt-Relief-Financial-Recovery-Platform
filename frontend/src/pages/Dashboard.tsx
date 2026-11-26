import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../services/api';
import { DashboardSummary, DashboardCharts, Loan } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { EmptyState } from '../components/common/EmptyState';
import { DebtDistributionChart } from '../components/charts/DebtDistributionChart';
import { IncomeVsObligationsChart } from '../components/charts/IncomeVsObligationsChart';
import { StressGauge } from '../components/charts/StressGauge';
import { LoanFormModal } from '../components/loans/LoanFormModal';
import {
  DollarSign,
  TrendingUp,
  AlertTriangle,
  CreditCard,
  Plus,
  Scale,
  FileText,
  Activity,
  ArrowRight,
  ShieldCheck,
  CheckCircle2
} from 'lucide-react';

export const Dashboard: React.FC = () => {
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [charts, setCharts] = useState<DashboardCharts | null>(null);
  const [recentLoans, setRecentLoans] = useState<Loan[]>([]);
  const [loading, setLoading] = useState(true);
  const [isAddLoanModalOpen, setIsAddLoanModalOpen] = useState(false);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const [sumRes, chartRes, loansRes] = await Promise.all([
        api.dashboard.getSummary(),
        api.dashboard.getCharts(),
        api.loans.getAll({ sort_by: 'outstanding_balance', sort_order: 'desc' }),
      ]);
      setSummary(sumRes.data);
      setCharts(chartRes.data);
      setRecentLoans(loansRes.data.slice(0, 5));
    } catch (err) {
      console.error('Failed to load dashboard data:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const handleSaveLoan = async (loanData: Partial<Loan>) => {
    await api.loans.create(loanData);
    await fetchDashboardData();
  };

  if (loading) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-8 w-8 animate-spin rounded-full border-4 border-teal-500 border-t-transparent" />
      </div>
    );
  }

  const hasLoans = recentLoans.length > 0;

  return (
    <div className="space-y-6">
      {/* Welcome Banner */}
      <div className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-slate-900 via-slate-800 to-slate-900 p-6 text-white shadow-lg">
        <div className="relative z-10 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <div>
            <span className="inline-flex items-center gap-1.5 rounded-full bg-teal-500/20 px-3 py-1 text-xs font-semibold text-teal-300 border border-teal-500/30 mb-2">
              <Activity className="h-3.5 w-3.5" />
              Verified Financial Intelligence Active
            </span>
            <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-white">
              Financial Recovery Command Center
            </h2>
            <p className="mt-1 text-xs sm:text-sm text-slate-300 max-w-xl">
              Track debt obligations, calculate verified settlement feasibility ranges, and generate lender-ready hardship letters.
            </p>
          </div>
          <div className="flex flex-wrap gap-2.5">
            <Button
              onClick={() => setIsAddLoanModalOpen(true)}
              variant="primary"
              size="sm"
              icon={<Plus className="h-4 w-4" />}
            >
              Add Loan Account
            </Button>
            <Link to="/advisor">
              <Button variant="secondary" size="sm" icon={<Scale className="h-4 w-4" />}>
                Settlement Advisor
              </Button>
            </Link>
          </div>
        </div>
      </div>

      {/* Primary Financial Metric Cards */}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {/* Total Debt */}
        <Card className="border-l-4 border-l-slate-900">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Total Outstanding Debt</span>
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-slate-100 text-slate-700">
              <CreditCard className="h-4 w-4" />
            </div>
          </div>
          <div className="mt-2 flex items-baseline gap-2">
            <span className="text-2xl font-bold text-slate-900">
              ${summary?.total_debt.toLocaleString() || '0'}
            </span>
          </div>
          <p className="text-[11px] text-slate-500 mt-1">Across {summary?.active_loans_count || 0} active debt facilities</p>
        </Card>

        {/* Monthly EMI Obligation */}
        <Card className="border-l-4 border-l-amber-500">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Total Monthly EMI</span>
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-amber-50 text-amber-600">
              <TrendingUp className="h-4 w-4" />
            </div>
          </div>
          <div className="mt-2 flex items-baseline gap-2">
            <span className="text-2xl font-bold text-slate-900">
              ${summary?.total_monthly_emi.toLocaleString() || '0'}
            </span>
            <span className="text-xs font-semibold text-amber-600">
              / month
            </span>
          </div>
          <p className="text-[11px] text-slate-500 mt-1">
            EMI burden: {summary?.emi_to_income_ratio || 0}% of income
          </p>
        </Card>

        {/* Net Monthly Cash Flow */}
        <Card
          className={`border-l-4 ${
            (summary?.monthly_surplus || 0) >= 0 ? 'border-l-emerald-500' : 'border-l-rose-500'
          }`}
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Net Monthly Cash Flow</span>
            <div
              className={`flex h-8 w-8 items-center justify-center rounded-lg ${
                (summary?.monthly_surplus || 0) >= 0 ? 'bg-emerald-50 text-emerald-600' : 'bg-rose-50 text-rose-600'
              }`}
            >
              <DollarSign className="h-4 w-4" />
            </div>
          </div>
          <div className="mt-2 flex items-baseline gap-2">
            <span
              className={`text-2xl font-bold ${
                (summary?.monthly_surplus || 0) >= 0 ? 'text-emerald-700' : 'text-rose-700'
              }`}
            >
              ${summary?.monthly_surplus.toLocaleString() || '0'}
            </span>
          </div>
          <p className="text-[11px] text-slate-500 mt-1">
            Income minus essentials and all EMIs
          </p>
        </Card>

        {/* Delinquency & Stress */}
        <Card className="border-l-4 border-l-teal-600">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Overdue Accounts</span>
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-teal-50 text-teal-700">
              <AlertTriangle className="h-4 w-4" />
            </div>
          </div>
          <div className="mt-2 flex items-baseline gap-2">
            <span className="text-2xl font-bold text-slate-900">
              {summary?.overdue_loans_count || 0}
            </span>
            <span className="text-xs font-medium text-slate-500">accounts</span>
          </div>
          <div className="mt-1 flex items-center gap-1.5">
            <Badge
              variant={
                summary?.stress_level === 'Critical'
                  ? 'danger'
                  : summary?.stress_level === 'High'
                  ? 'warning'
                  : summary?.stress_level === 'Moderate'
                  ? 'info'
                  : 'success'
              }
              size="sm"
            >
              {summary?.stress_level || 'Low'} Stress
            </Badge>
          </div>
        </Card>
      </div>

      {/* Stress Meter & Guidance Alert */}
      {summary && (
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          <div className="lg:col-span-1">
            <StressGauge level={summary.stress_level} score={summary.stress_score} />
          </div>
          <div className="lg:col-span-2 rounded-xl border border-slate-200 bg-white p-4 shadow-sm flex flex-col justify-between">
            <div>
              <div className="flex items-center gap-2 font-bold text-sm text-slate-900 mb-1">
                <ShieldCheck className="h-4 w-4 text-teal-600" />
                <span>Deterministic Financial Health Assessment</span>
              </div>
              <p className="text-xs text-slate-600 leading-relaxed">
                {summary.monthly_surplus < 0
                  ? `Your expenses and debt obligations exceed your income by $${Math.abs(summary.monthly_surplus).toLocaleString()} each month. Immediate action is needed to prevent asset forfeiture or aggressive collections.`
                  : summary.emi_to_income_ratio > 40
                  ? `Your debt service consumes ${summary.emi_to_income_ratio}% of your monthly income (recommended ceiling is 35%). Initiating a restructuring or settlement offer will free up vital cash reserves.`
                  : `Your finances are in a manageable position with a positive surplus of $${summary.monthly_surplus.toLocaleString()}. You hold strong leverage to request penalty waivers or interest rate concessions.`}
              </p>
            </div>
            <div className="mt-3 pt-3 border-t border-slate-100 flex flex-wrap items-center justify-between gap-2 text-xs">
              <span className="text-slate-500">
                Settlement Savings Recorded: <strong className="text-emerald-700">${summary.total_settlement_savings_recorded.toLocaleString()}</strong>
              </span>
              <Link to="/advisor" className="font-semibold text-teal-600 hover:text-teal-700 flex items-center gap-1">
                Run Full Settlement Assessment <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            </div>
          </div>
        </div>
      )}

      {/* Charts Section */}
      {hasLoans ? (
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
          <Card title="Debt Allocation by Lender" subtitle="Breakdown of outstanding balance across creditors">
            {charts && <DebtDistributionChart data={charts.debt_by_lender} />}
          </Card>
          <Card title="Monthly Cash Flow Structure" subtitle="Verifiable income vs living essentials vs debt EMIs">
            {charts && <IncomeVsObligationsChart data={charts.income_vs_obligations} />}
          </Card>
        </div>
      ) : (
        <EmptyState
          icon={<CreditCard className="h-8 w-8 text-teal-600" />}
          title="No Debt Facilities Recorded"
          description="Add your current loan accounts or credit cards to generate real-time analytics, settlement offers, and negotiation drafts."
          actionLabel="Add Your First Loan"
          onAction={() => setIsAddLoanModalOpen(true)}
        />
      )}

      {/* Quick Loan Portfolio Table */}
      {hasLoans && (
        <Card
          title="Active Loan Accounts"
          subtitle="Top debt obligations prioritized by outstanding balance"
          action={
            <Link to="/loans">
              <Button variant="outline" size="sm" icon={<ArrowRight className="h-3.5 w-3.5" />}>
                View All Loans
              </Button>
            </Link>
          }
        >
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-slate-200 bg-slate-50/75 text-slate-500 uppercase tracking-wider font-semibold">
                <tr>
                  <th className="py-2.5 px-3">Lender & Type</th>
                  <th className="py-2.5 px-3">Account Ref</th>
                  <th className="py-2.5 px-3 text-right">Outstanding</th>
                  <th className="py-2.5 px-3 text-right">Monthly EMI</th>
                  <th className="py-2.5 px-3 text-center">Overdue</th>
                  <th className="py-2.5 px-3 text-center">Status</th>
                  <th className="py-2.5 px-3 text-right">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 font-medium">
                {recentLoans.map((loan) => (
                  <tr key={loan.id} className="hover:bg-slate-50/80 transition-colors">
                    <td className="py-3 px-3">
                      <div className="font-bold text-slate-900">{loan.lender_name}</div>
                      <div className="text-[10px] text-slate-500">{loan.loan_type}</div>
                    </td>
                    <td className="py-3 px-3 font-mono text-slate-600">
                      {loan.masked_account_reference}
                    </td>
                    <td className="py-3 px-3 text-right font-bold text-slate-900">
                      ${loan.outstanding_balance.toLocaleString()}
                    </td>
                    <td className="py-3 px-3 text-right text-slate-700">
                      ${loan.monthly_emi.toLocaleString()}
                    </td>
                    <td className="py-3 px-3 text-center">
                      {loan.overdue_days > 0 ? (
                        <span className="font-semibold text-rose-600">{loan.overdue_days} days</span>
                      ) : (
                        <span className="text-emerald-600 font-medium">Current</span>
                      )}
                    </td>
                    <td className="py-3 px-3 text-center">
                      <Badge
                        variant={
                          loan.status === 'Active'
                            ? 'info'
                            : loan.status === 'Overdue' || loan.status === 'Critical Default'
                            ? 'danger'
                            : loan.status === 'In Negotiation'
                            ? 'warning'
                            : 'success'
                        }
                        size="sm"
                      >
                        {loan.status}
                      </Badge>
                    </td>
                    <td className="py-3 px-3 text-right">
                      <Link
                        to={`/loans/${loan.id}`}
                        className="text-teal-600 hover:text-teal-800 font-semibold text-xs"
                      >
                        Details &rarr;
                      </Link>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </Card>
      )}

      {/* Add Loan Modal */}
      <LoanFormModal
        isOpen={isAddLoanModalOpen}
        onClose={() => setIsAddLoanModalOpen(false)}
        onSave={handleSaveLoan}
      />
    </div>
  );
};
