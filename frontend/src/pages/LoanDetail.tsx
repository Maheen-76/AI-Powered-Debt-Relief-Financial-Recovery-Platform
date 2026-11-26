import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { api } from '../services/api';
import { Loan, RepaymentRecord } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { LoanFormModal } from '../components/loans/LoanFormModal';
import { RecordRepaymentModal } from '../components/loans/RecordRepaymentModal';
import {
  CreditCard,
  ArrowLeft,
  Edit2,
  DollarSign,
  Scale,
  FileText,
  Calendar,
  AlertTriangle,
  Clock,
  ShieldCheck,
  CheckCircle2
} from 'lucide-react';

export const LoanDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const [loan, setLoan] = useState<Loan | null>(null);
  const [repayments, setRepayments] = useState<RepaymentRecord[]>([]);
  const [loading, setLoading] = useState(true);

  // Modals
  const [isEditModalOpen, setIsEditModalOpen] = useState(false);
  const [isRepayModalOpen, setIsRepayModalOpen] = useState(false);

  const fetchLoanData = async () => {
    if (!id) return;
    try {
      setLoading(true);
      const [loanRes, repRes] = await Promise.all([
        api.loans.getById(parseInt(id, 10)),
        api.repayments.getAll(),
      ]);
      setLoan(loanRes.data);
      // Filter repayments for this loan
      setRepayments(repRes.data.filter((r) => r.loan_id === parseInt(id, 10)));
    } catch (err) {
      console.error('Failed to load loan details:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLoanData();
  }, [id]);

  const handleUpdate = async (loanData: Partial<Loan>) => {
    if (!loan) return;
    await api.loans.update(loan.id, loanData);
    await fetchLoanData();
  };

  const handleRecordPayment = async (data: any) => {
    await api.repayments.record(data);
    await fetchLoanData();
  };

  if (loading) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-8 w-8 animate-spin rounded-full border-4 border-teal-500 border-t-transparent" />
      </div>
    );
  }

  if (!loan) {
    return (
      <div className="rounded-xl bg-white p-8 text-center border border-slate-200">
        <h3 className="text-base font-bold text-slate-900">Loan Facility Not Found</h3>
        <p className="mt-1 text-xs text-slate-500">The requested debt record does not exist or you do not have permission to view it.</p>
        <Link to="/loans" className="mt-4 inline-block">
          <Button variant="outline" size="sm">Back to Loan Portfolio</Button>
        </Link>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Top Breadcrumb & Actions */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div className="flex items-center gap-3">
          <button
            onClick={() => navigate('/loans')}
            className="rounded-lg p-2 text-slate-500 hover:bg-slate-100 transition-colors"
            title="Back to portfolio"
          >
            <ArrowLeft className="h-5 w-5" />
          </button>
          <div>
            <div className="flex items-center gap-2">
              <h2 className="text-xl font-bold text-slate-900 sm:text-2xl">{loan.lender_name}</h2>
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
              >
                {loan.status}
              </Badge>
            </div>
            <p className="text-xs text-slate-500 font-mono mt-0.5">
              {loan.loan_type} &bull; Ref: {loan.masked_account_reference}
            </p>
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => setIsEditModalOpen(true)}
            icon={<Edit2 className="h-3.5 w-3.5" />}
          >
            Edit Loan
          </Button>
          <Button
            variant="primary"
            size="sm"
            onClick={() => setIsRepayModalOpen(true)}
            icon={<DollarSign className="h-3.5 w-3.5" />}
          >
            Record Payment
          </Button>
        </div>
      </div>

      {/* Main Stats Grid */}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card className="border-t-4 border-t-slate-900">
          <span className="text-[11px] font-semibold text-slate-500 uppercase">Current Outstanding</span>
          <div className="text-2xl font-bold text-slate-900 mt-1">
            ${loan.outstanding_balance.toLocaleString()}
          </div>
          <span className="text-[11px] text-slate-500">Original: ${loan.original_amount.toLocaleString()}</span>
        </Card>

        <Card className="border-t-4 border-t-amber-500">
          <span className="text-[11px] font-semibold text-slate-500 uppercase">Monthly EMI</span>
          <div className="text-2xl font-bold text-amber-600 mt-1">
            ${loan.monthly_emi.toLocaleString()}
          </div>
          <span className="text-[11px] text-slate-500">Interest: {loan.interest_rate || 0}% per annum</span>
        </Card>

        <Card className="border-t-4 border-t-rose-600">
          <span className="text-[11px] font-semibold text-slate-500 uppercase">Overdue Status</span>
          <div className="text-2xl font-bold text-rose-600 mt-1">
            {loan.overdue_days > 0 ? `${loan.overdue_days} Days` : 'Current'}
          </div>
          <span className="text-[11px] text-slate-500">Missed: ${loan.missed_installments_amount.toLocaleString()}</span>
        </Card>

        <Card className="border-t-4 border-t-teal-600">
          <span className="text-[11px] font-semibold text-slate-500 uppercase">Repayment Runway</span>
          <div className="text-2xl font-bold text-teal-700 mt-1">
            {loan.monthly_emi > 0
              ? `${Math.ceil(loan.outstanding_balance / loan.monthly_emi)} Mos`
              : 'N/A'}
          </div>
          <span className="text-[11px] text-slate-500">Next due: {loan.next_due_date || 'Unspecified'}</span>
        </Card>
      </div>

      {/* Dedicated Scenario Action Launchers */}
      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        <div className="rounded-2xl border border-teal-200 bg-gradient-to-br from-teal-50 to-emerald-50/40 p-5 shadow-xs">
          <div className="flex items-center gap-2.5 text-teal-900 font-bold text-sm mb-1">
            <Scale className="h-5 w-5 text-teal-700" />
            <span>Scenario 1: AI-Powered Settlement Recommendation</span>
          </div>
          <p className="text-xs text-slate-600 leading-relaxed">
            Evaluate conservative, balanced, and restructure scenarios for this specific debt balance. Calculate verified surplus and affordability buffers.
          </p>
          <div className="mt-4">
            <Link to={`/advisor?loanId=${loan.id}`}>
              <Button size="sm" variant="primary">
                Launch Settlement Advisor for This Loan &rarr;
              </Button>
            </Link>
          </div>
        </div>

        <div className="rounded-2xl border border-sky-200 bg-gradient-to-br from-sky-50 to-indigo-50/40 p-5 shadow-xs">
          <div className="flex items-center gap-2.5 text-sky-900 font-bold text-sm mb-1">
            <FileText className="h-5 w-5 text-sky-700" />
            <span>Scenario 2: Intelligent Negotiation Letter Generation</span>
          </div>
          <p className="text-xs text-slate-600 leading-relaxed">
            Generate an official settlement offer, EMI restructuring request, or hardship moratorium letter tailored to {loan.lender_name}.
          </p>
          <div className="mt-4">
            <Link to={`/letters?loanId=${loan.id}`}>
              <Button size="sm" variant="secondary">
                Generate Official Negotiation Letter &rarr;
              </Button>
            </Link>
          </div>
        </div>
      </div>

      {/* Additional Notes & Facility Metadata */}
      {loan.notes && (
        <Card title="Borrower Notes & Hardship Background">
          <p className="text-xs text-slate-700 leading-relaxed whitespace-pre-wrap">{loan.notes}</p>
        </Card>
      )}

      {/* Repayments History on this Loan */}
      <Card title="Payment & Settlement Record History" subtitle="Audit trail of verified transactions disbursed on this facility">
        {repayments.length === 0 ? (
          <div className="py-8 text-center text-xs text-slate-400">
            No payments or settlements recorded yet for this facility.
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-slate-200 bg-slate-50 text-slate-500 uppercase font-semibold">
                <tr>
                  <th className="py-2.5 px-3">Date</th>
                  <th className="py-2.5 px-3">Payment Classification</th>
                  <th className="py-2.5 px-3">Reference / UTR</th>
                  <th className="py-2.5 px-3 text-right">Amount Paid</th>
                  <th className="py-2.5 px-3 text-right">Remaining Balance</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 font-medium">
                {repayments.map((r) => (
                  <tr key={r.id}>
                    <td className="py-2.5 px-3 text-slate-700">{r.payment_date}</td>
                    <td className="py-2.5 px-3 font-semibold text-slate-900">{r.payment_type}</td>
                    <td className="py-2.5 px-3 font-mono text-slate-500">{r.reference_number || '—'}</td>
                    <td className="py-2.5 px-3 text-right font-bold text-emerald-700">
                      ${r.amount_paid.toLocaleString()}
                    </td>
                    <td className="py-2.5 px-3 text-right font-bold text-slate-900">
                      ${r.remaining_balance_after.toLocaleString()}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </Card>

      {/* Edit Modal */}
      <LoanFormModal
        isOpen={isEditModalOpen}
        onClose={() => setIsEditModalOpen(false)}
        onSave={handleUpdate}
        initialData={loan}
      />

      {/* Record Repayment Modal */}
      <RecordRepaymentModal
        isOpen={isRepayModalOpen}
        onClose={() => setIsRepayModalOpen(false)}
        onRecord={handleRecordPayment}
        loan={loan}
      />
    </div>
  );
};
