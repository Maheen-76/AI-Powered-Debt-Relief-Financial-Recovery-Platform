import React, { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { Loan, SettlementAnalysisResponse, ScenarioDetail } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { StressGauge } from '../components/charts/StressGauge';
import {
  Scale,
  DollarSign,
  TrendingUp,
  AlertTriangle,
  ShieldCheck,
  CheckCircle2,
  FileText,
  Sparkles,
  HelpCircle,
  ArrowRight,
  ShieldAlert,
  ChevronDown,
  Info
} from 'lucide-react';

export const SettlementAdvisor: React.FC = () => {
  const [searchParams] = useSearchParams();
  const preselectedLoanId = searchParams.get('loanId');
  const { user } = useAuth();

  const [loans, setLoans] = useState<Loan[]>([]);
  const [selectedLoanId, setSelectedLoanId] = useState<string>(preselectedLoanId || '');
  
  // Input fields
  const [formData, setFormData] = useState({
    current_outstanding: '25000',
    monthly_income: user?.monthly_income?.toString() || '4500',
    essential_expenses: user?.essential_expenses?.toString() || '2600',
    total_monthly_emi: '750',
    other_debt_payments: '150',
    current_savings: user?.current_savings?.toString() || '4000',
    overdue_days: '60',
    proposed_repayment_capacity: '12000',
    expected_income_changes: '',
    borrower_hardship_reason: 'Job restructuring and temporary family medical expenses',
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<SettlementAnalysisResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [saveSuccess, setSaveSuccess] = useState(false);

  // Load loans
  useEffect(() => {
    const fetchLoans = async () => {
      try {
        const res = await api.loans.getAll();
        setLoans(res.data);
        if (preselectedLoanId) {
          const matched = res.data.find((l) => l.id === parseInt(preselectedLoanId, 10));
          if (matched) {
            populateFromLoan(matched);
          }
        } else if (res.data.length > 0) {
          setSelectedLoanId(res.data[0].id.toString());
          populateFromLoan(res.data[0]);
        }
      } catch (err) {
        console.error('Failed to load loans:', err);
      }
    };
    fetchLoans();
  }, [preselectedLoanId]);

  const populateFromLoan = (loan: Loan) => {
    setSelectedLoanId(loan.id.toString());
    setFormData((prev) => ({
      ...prev,
      current_outstanding: loan.outstanding_balance.toString(),
      total_monthly_emi: loan.monthly_emi.toString(),
      overdue_days: loan.overdue_days.toString(),
      proposed_repayment_capacity: Math.round(loan.outstanding_balance * 0.5).toString(),
      borrower_hardship_reason: loan.notes || prev.borrower_hardship_reason,
    }));
  };

  const handleLoanSelectChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const val = e.target.value;
    setSelectedLoanId(val);
    if (val) {
      const loan = loans.find((l) => l.id === parseInt(val, 10));
      if (loan) populateFromLoan(loan);
    }
  };

  const handleRunAnalysis = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSaveSuccess(false);

    const outstanding = parseFloat(formData.current_outstanding);
    const income = parseFloat(formData.monthly_income);
    const expenses = parseFloat(formData.essential_expenses);

    if (isNaN(outstanding) || outstanding <= 0) {
      setError('Please provide a valid current outstanding debt balance.');
      return;
    }
    if (isNaN(income) || income < 0) {
      setError('Please provide a valid monthly income.');
      return;
    }

    try {
      setLoading(true);
      const payload = {
        loan_id: selectedLoanId ? parseInt(selectedLoanId, 10) : undefined,
        current_outstanding: outstanding,
        monthly_income: income,
        essential_expenses: isNaN(expenses) ? 0 : expenses,
        total_monthly_emi: parseFloat(formData.total_monthly_emi) || 0,
        other_debt_payments: parseFloat(formData.other_debt_payments) || 0,
        current_savings: parseFloat(formData.current_savings) || 0,
        overdue_days: parseInt(formData.overdue_days, 10) || 0,
        proposed_repayment_capacity: parseFloat(formData.proposed_repayment_capacity) || 0,
        expected_income_changes: formData.expected_income_changes.trim() || undefined,
        borrower_hardship_reason: formData.borrower_hardship_reason.trim() || undefined,
      };

      const res = await api.settlement.runAnalysis(payload);
      setResult(res.data);
      setSaveSuccess(true);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Settlement analysis calculation failed.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <div className="flex items-center gap-2 text-teal-700 text-xs font-bold tracking-wide uppercase mb-1">
          <Scale className="h-4 w-4" />
          <span>Scenario 1: AI-Powered Settlement Engine</span>
        </div>
        <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900">
          Settlement Advisor & Feasibility Engine
        </h2>
        <p className="text-xs text-slate-500 mt-0.5">
          Evaluate mathematically grounded settlement scenarios, calculate verified cash flow buffers, and receive Gemini-powered negotiation strategy.
        </p>
      </div>

      <div className="grid grid-cols-1 gap-6 lg:grid-cols-12">
        {/* Left Input Form (5 cols) */}
        <div className="lg:col-span-5">
          <Card title="Borrower Financial Input Snapshot" subtitle="Update current financial metrics or select a saved loan">
            <form onSubmit={handleRunAnalysis} className="space-y-3.5">
              {error && (
                <div className="rounded-lg bg-rose-50 p-2.5 text-xs text-rose-700 border border-rose-200">
                  {error}
                </div>
              )}

              {/* Loan Selector */}
              {loans.length > 0 && (
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Select Existing Loan (Autofill)
                  </label>
                  <select
                    value={selectedLoanId}
                    onChange={handleLoanSelectChange}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs bg-slate-50 focus:border-teal-500 focus:outline-none focus:bg-white"
                  >
                    <option value="">Custom / Unlinked Debt Balance</option>
                    {loans.map((l) => (
                      <option key={l.id} value={l.id}>
                        {l.lender_name} ({l.masked_account_reference}) - ${l.outstanding_balance.toLocaleString()}
                      </option>
                    ))}
                  </select>
                </div>
              )}

              {/* Outstanding Debt */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">
                  Current Outstanding Debt ($) *
                </label>
                <input
                  type="number"
                  step="0.01"
                  required
                  value={formData.current_outstanding}
                  onChange={(e) => setFormData({ ...formData, current_outstanding: e.target.value })}
                  className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                />
              </div>

              {/* Monthly Income & Essentials */}
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Monthly Income ($) *
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    value={formData.monthly_income}
                    onChange={(e) => setFormData({ ...formData, monthly_income: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Essential Living ($) *
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    required
                    value={formData.essential_expenses}
                    onChange={(e) => setFormData({ ...formData, essential_expenses: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>

              {/* EMIs and Other Debts */}
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Total Monthly EMIs ($)
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    value={formData.total_monthly_emi}
                    onChange={(e) => setFormData({ ...formData, total_monthly_emi: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Other Debt Payments ($)
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    value={formData.other_debt_payments}
                    onChange={(e) => setFormData({ ...formData, other_debt_payments: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>

              {/* Savings and Overdue Days */}
              <div className="grid grid-cols-2 gap-3">
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Current Savings ($)
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    value={formData.current_savings}
                    onChange={(e) => setFormData({ ...formData, current_savings: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-xs font-semibold text-slate-700 mb-1">
                    Days Overdue
                  </label>
                  <input
                    type="number"
                    min="0"
                    value={formData.overdue_days}
                    onChange={(e) => setFormData({ ...formData, overdue_days: e.target.value })}
                    className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                  />
                </div>
              </div>

              {/* Proposed Repayment Capacity */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">
                  Proposed Lump-Sum Offer ($)
                </label>
                <input
                  type="number"
                  step="0.01"
                  value={formData.proposed_repayment_capacity}
                  onChange={(e) => setFormData({ ...formData, proposed_repayment_capacity: e.target.value })}
                  placeholder="Estimated amount you can mobilize"
                  className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                />
              </div>

              {/* Hardship Reason */}
              <div>
                <label className="block text-xs font-semibold text-slate-700 mb-1">
                  Verifiable Hardship Reason
                </label>
                <textarea
                  rows={2}
                  value={formData.borrower_hardship_reason}
                  onChange={(e) => setFormData({ ...formData, borrower_hardship_reason: e.target.value })}
                  placeholder="e.g. Layoff in Q2, medical treatment hospitalization"
                  className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none"
                />
              </div>

              <Button type="submit" loading={loading} className="w-full mt-2" size="md">
                Compute Scenarios & Generate Guidance
              </Button>
            </form>
          </Card>
        </div>

        {/* Right Output Area (7 cols) */}
        <div className="lg:col-span-7 space-y-5">
          {saveSuccess && (
            <div className="flex items-center gap-2 rounded-xl bg-emerald-50 p-3 text-xs text-emerald-800 border border-emerald-200">
              <CheckCircle2 className="h-4 w-4 text-emerald-600 shrink-0" />
              <span>
                Deterministic analysis successfully computed and permanently saved to recovery history.
              </span>
            </div>
          )}

          {result ? (
            <>
              {/* Calculated Metrics Grid */}
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
                <Card className="p-3 text-center">
                  <span className="text-[10px] text-slate-500 font-semibold uppercase block">Monthly Surplus</span>
                  <span
                    className={`text-lg font-bold block mt-1 ${
                      result.metrics.monthly_surplus >= 0 ? 'text-emerald-700' : 'text-rose-700'
                    }`}
                  >
                    ${result.metrics.monthly_surplus.toLocaleString()}
                  </span>
                </Card>

                <Card className="p-3 text-center">
                  <span className="text-[10px] text-slate-500 font-semibold uppercase block">EMI-to-Income</span>
                  <span className="text-lg font-bold text-amber-600 block mt-1">
                    {result.metrics.emi_to_income_ratio}%
                  </span>
                </Card>

                <Card className="p-3 text-center">
                  <span className="text-[10px] text-slate-500 font-semibold uppercase block">Protected Buffer</span>
                  <span className="text-lg font-bold text-teal-700 block mt-1">
                    ${result.metrics.recommended_emergency_buffer.toLocaleString()}
                  </span>
                </Card>

                <Card className="p-3 text-center">
                  <span className="text-[10px] text-slate-500 font-semibold uppercase block">Available Liquidity</span>
                  <span className="text-lg font-bold text-slate-900 block mt-1">
                    ${result.metrics.effective_available_savings.toLocaleString()}
                  </span>
                </Card>
              </div>

              {/* Stress Level & Factors */}
              <StressGauge level={result.metrics.stress_level} score={result.metrics.stress_score} />

              {result.metrics.stress_factors.length > 0 && (
                <Card title="Stress Factors & Risk Assessment" subtitle="Automated mathematical diagnosis of financial stress drivers">
                  <ul className="space-y-1.5 text-xs text-slate-600">
                    {result.metrics.stress_factors.map((f, i) => (
                      <li key={i} className="flex items-start gap-2">
                        <span className="text-rose-500 font-bold shrink-0">&bull;</span>
                        <span>{f}</span>
                      </li>
                    ))}
                  </ul>
                </Card>
              )}

              {/* 3 Illustrative Settlement Scenarios */}
              <div>
                <h3 className="text-sm font-bold text-slate-900 mb-3 flex items-center gap-2">
                  <Scale className="h-4 w-4 text-teal-600" />
                  <span>3 Illustrative Settlement Scenarios</span>
                </h3>

                <div className="space-y-4">
                  {result.scenarios.map((scen: ScenarioDetail) => (
                    <div
                      key={scen.id}
                      className={`rounded-2xl border p-5 transition-all bg-white shadow-xs ${
                        scen.id === 'balanced'
                          ? 'border-teal-500 ring-2 ring-teal-500/10'
                          : 'border-slate-200'
                      }`}
                    >
                      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 border-b border-slate-100 pb-3 mb-3">
                        <div>
                          <div className="flex items-center gap-2">
                            <h4 className="text-sm font-bold text-slate-900">{scen.name}</h4>
                            {scen.id === 'balanced' && (
                              <Badge variant="success" size="sm">Recommended</Badge>
                            )}
                          </div>
                          <p className="text-[11px] text-slate-500 mt-0.5">{scen.target_lender_profile}</p>
                        </div>
                        <div className="text-right">
                          <span className="text-xl font-black text-slate-900 block">
                            ${scen.offer_amount.toLocaleString()}
                          </span>
                          <span className="text-[11px] font-semibold text-teal-600">
                            {scen.offer_percentage}% of balance (Waiver: ${scen.potential_reduction.toLocaleString()})
                          </span>
                        </div>
                      </div>

                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs mb-3">
                        <div className="rounded-xl bg-slate-50 p-2.5">
                          <span className="font-semibold text-slate-700 block mb-1">Repayment Structure</span>
                          <p className="text-slate-600">{scen.repayment_structure}</p>
                        </div>
                        <div className="rounded-xl bg-slate-50 p-2.5">
                          <span className="font-semibold text-slate-700 block mb-1">Feasibility & Cash Flow</span>
                          <p className="text-slate-600">
                            Rating: <strong className="text-slate-900">{scen.feasibility_rating}</strong>
                          </p>
                        </div>
                      </div>

                      {/* Pros & Cons */}
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-[11px] mb-3">
                        <div className="rounded-lg bg-emerald-50/60 p-2.5 text-emerald-900">
                          <span className="font-bold block mb-1">Key Advantages:</span>
                          <ul className="space-y-1 list-disc list-inside">
                            {scen.pros.map((p, idx) => (
                              <li key={idx}>{p}</li>
                            ))}
                          </ul>
                        </div>
                        <div className="rounded-lg bg-rose-50/60 p-2.5 text-rose-900">
                          <span className="font-bold block mb-1">Limitations & Risks:</span>
                          <ul className="space-y-1 list-disc list-inside">
                            {scen.cons.map((c, idx) => (
                              <li key={idx}>{c}</li>
                            ))}
                          </ul>
                        </div>
                      </div>

                      <p className="text-[11px] text-slate-500 leading-relaxed mb-3">
                        <strong>Credit Bureau Reporting:</strong> {scen.credit_score_impact}
                      </p>

                      <div className="flex justify-end pt-2 border-t border-slate-100">
                        <Link
                          to={`/letters?docType=settlement_request&lumpSum=${scen.offer_amount}&outstanding=${result.input_snapshot.current_outstanding}`}
                        >
                          <Button size="sm" variant="outline" icon={<FileText className="h-3.5 w-3.5" />}>
                            Draft Letter for This Offer &rarr;
                          </Button>
                        </Link>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Gemini AI Guidance Drawer */}
              <Card
                className="border-teal-500/30 bg-gradient-to-br from-teal-50/20 via-white to-emerald-50/20"
                title="AI-Powered Financial Insights & Strategy"
                subtitle={result.guidance.is_ai_generated ? 'Generated with Google Gemini AI' : 'Generated with Deterministic Expert Engine'}
              >
                <div className="space-y-4 text-xs">
                  <div className="rounded-xl bg-slate-900 text-white p-3.5 leading-relaxed">
                    <p className="text-slate-300 font-semibold mb-1">Executive Summary:</p>
                    <p className="text-xs text-white">{result.guidance.executive_summary}</p>
                  </div>

                  {/* Personalized Strategy */}
                  {result.guidance.personalized_strategy.length > 0 && (
                    <div>
                      <h4 className="font-bold text-slate-900 mb-1.5 flex items-center gap-1.5">
                        <Sparkles className="h-3.5 w-3.5 text-teal-600" />
                        <span>Personalized Negotiation Tactics</span>
                      </h4>
                      <ul className="space-y-1 text-slate-600 pl-4 list-disc">
                        {result.guidance.personalized_strategy.map((s, idx) => (
                          <li key={idx}>{s}</li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {/* Talking points */}
                  {result.guidance.lender_talking_points.length > 0 && (
                    <div>
                      <h4 className="font-bold text-slate-900 mb-1.5 flex items-center gap-1.5">
                        <ShieldCheck className="h-3.5 w-3.5 text-teal-600" />
                        <span>Lender Meeting Talking Points</span>
                      </h4>
                      <ul className="space-y-1 text-slate-600 pl-4 list-disc">
                        {result.guidance.lender_talking_points.map((tp, idx) => (
                          <li key={idx}>{tp}</li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {/* Action Plan */}
                  {result.guidance.recommended_action_plan.length > 0 && (
                    <div>
                      <h4 className="font-bold text-slate-900 mb-1.5 flex items-center gap-1.5">
                        <CheckCircle2 className="h-3.5 w-3.5 text-teal-600" />
                        <span>Borrower Action Plan</span>
                      </h4>
                      <ol className="space-y-1 text-slate-600 pl-4 list-decimal">
                        {result.guidance.recommended_action_plan.map((ap, idx) => (
                          <li key={idx}>{ap}</li>
                        ))}
                      </ol>
                    </div>
                  )}

                  {/* Questions to ask */}
                  {result.guidance.questions_to_ask_lender.length > 0 && (
                    <div>
                      <h4 className="font-bold text-slate-900 mb-1.5 flex items-center gap-1.5">
                        <HelpCircle className="h-3.5 w-3.5 text-teal-600" />
                        <span>Critical Questions to Ask the Lender</span>
                      </h4>
                      <ul className="space-y-1 text-slate-600 pl-4 list-disc">
                        {result.guidance.questions_to_ask_lender.map((q, idx) => (
                          <li key={idx}>{q}</li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {/* Disclaimer banner */}
                  <div className="rounded-lg bg-amber-50 p-2.5 text-[10px] text-amber-800 border border-amber-200 leading-tight">
                    <ShieldAlert className="inline h-3 w-3 mr-1 text-amber-600" />
                    {result.guidance.ai_disclaimer}
                  </div>
                </div>
              </Card>
            </>
          ) : (
            <div className="rounded-2xl border-2 border-dashed border-slate-200 bg-slate-50/60 p-12 text-center">
              <Scale className="h-10 w-10 text-slate-400 mx-auto mb-3" />
              <h3 className="text-base font-bold text-slate-800">No Assessment Computed Yet</h3>
              <p className="text-xs text-slate-500 max-w-md mx-auto mt-1 leading-relaxed">
                Fill in your verifiable financial numbers on the left and click "Compute Scenarios" to run our deterministic calculations engine and Gemini AI guidance.
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
