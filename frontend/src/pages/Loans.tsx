import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../services/api';
import { Loan, LoanSummaryStats } from '../types';
import { Card } from '../components/common/Card';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { EmptyState } from '../components/common/EmptyState';
import { LoanFormModal } from '../components/loans/LoanFormModal';
import { LoanDeleteModal } from '../components/loans/LoanDeleteModal';
import { RecordRepaymentModal } from '../components/loans/RecordRepaymentModal';
import {
  CreditCard,
  Plus,
  Search,
  Filter,
  Edit2,
  Trash2,
  DollarSign,
  Scale,
  FileText,
  AlertTriangle
} from 'lucide-react';

export const Loans: React.FC = () => {
  const [loans, setLoans] = useState<Loan[]>([]);
  const [stats, setStats] = useState<LoanSummaryStats | null>(null);
  const [loading, setLoading] = useState(true);

  // Filters & Sorting
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('');
  const [typeFilter, setTypeFilter] = useState('');
  const [sortBy, setSortBy] = useState('outstanding_balance');
  const [sortOrder, setSortOrder] = useState('desc');

  // Modals state
  const [isFormModalOpen, setIsFormModalOpen] = useState(false);
  const [editingLoan, setEditingLoan] = useState<Loan | null>(null);
  const [isDeleteModalOpen, setIsDeleteModalOpen] = useState(false);
  const [deletingLoan, setDeletingLoan] = useState<Loan | null>(null);
  const [deleteLoading, setDeleteLoading] = useState(false);

  // Repayment modal
  const [isRepayModalOpen, setIsRepayModalOpen] = useState(false);
  const [repayingLoan, setRepayingLoan] = useState<Loan | null>(null);

  const fetchLoans = async () => {
    try {
      setLoading(true);
      const [loansRes, statsRes] = await Promise.all([
        api.loans.getAll({
          search: search.trim() || undefined,
          status: statusFilter || undefined,
          loan_type: typeFilter || undefined,
          sort_by: sortBy,
          sort_order: sortOrder,
        }),
        api.loans.getStats(),
      ]);
      setLoans(loansRes.data);
      setStats(statsRes.data);
    } catch (err) {
      console.error('Failed to load loans:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLoans();
  }, [search, statusFilter, typeFilter, sortBy, sortOrder]);

  const handleCreateOrUpdate = async (loanData: Partial<Loan>) => {
    if (editingLoan) {
      await api.loans.update(editingLoan.id, loanData);
    } else {
      await api.loans.create(loanData);
    }
    await fetchLoans();
  };

  const handleDeleteConfirm = async () => {
    if (!deletingLoan) return;
    try {
      setDeleteLoading(true);
      await api.loans.delete(deletingLoan.id);
      setIsDeleteModalOpen(false);
      setDeletingLoan(null);
      await fetchLoans();
    } catch (err) {
      console.error('Delete loan failed:', err);
    } finally {
      setDeleteLoading(false);
    }
  };

  const handleRecordPayment = async (data: any) => {
    await api.repayments.record(data);
    await fetchLoans();
  };

  return (
    <div className="space-y-6">
      {/* Header and Add Button */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h2 className="text-xl font-bold text-slate-900 tracking-tight sm:text-2xl">
            Loan & Debt Facility Portfolio
          </h2>
          <p className="text-xs text-slate-500 mt-0.5">
            Manage all active, delinquent, and settled liabilities with bank-level precision.
          </p>
        </div>
        <Button
          onClick={() => {
            setEditingLoan(null);
            setIsFormModalOpen(true);
          }}
          icon={<Plus className="h-4 w-4" />}
        >
          Add Debt Facility
        </Button>
      </div>

      {/* Aggregate Stats Banner */}
      {stats && (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-xs">
            <span className="text-[11px] font-semibold text-slate-500 uppercase">Total Outstanding</span>
            <div className="text-lg font-bold text-slate-900 mt-1">
              ${stats.total_outstanding.toLocaleString()}
            </div>
            <span className="text-[10px] text-slate-500">{stats.active_loans_count} active facilities</span>
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-xs">
            <span className="text-[11px] font-semibold text-slate-500 uppercase">Monthly EMI Obligation</span>
            <div className="text-lg font-bold text-amber-600 mt-1">
              ${stats.total_monthly_emi.toLocaleString()}
            </div>
            <span className="text-[10px] text-slate-500">Scheduled monthly payout</span>
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-xs">
            <span className="text-[11px] font-semibold text-slate-500 uppercase">Overdue Accounts</span>
            <div className="text-lg font-bold text-rose-600 mt-1">
              {stats.overdue_loans_count}
            </div>
            <span className="text-[10px] text-slate-500">{stats.critical_loans_count} in critical default</span>
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-3.5 shadow-xs">
            <span className="text-[11px] font-semibold text-slate-500 uppercase">Settled Accounts</span>
            <div className="text-lg font-bold text-emerald-600 mt-1">
              {stats.settled_loans_count}
            </div>
            <span className="text-[10px] text-slate-500">Successfully closed / resolved</span>
          </div>
        </div>
      )}

      {/* Filter and Search Controls */}
      <Card className="p-4">
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {/* Search */}
          <div className="relative">
            <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
            <input
              type="text"
              placeholder="Search lender or account ref..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              className="w-full rounded-lg border border-slate-300 py-1.5 pl-9 pr-3 text-xs focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500"
            />
          </div>

          {/* Status Filter */}
          <div>
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 bg-white text-slate-700"
            >
              <option value="">All Statuses</option>
              <option value="Active">Active / Good Standing</option>
              <option value="Overdue">Overdue / Delinquent</option>
              <option value="Critical Default">Critical Default (90+ Days)</option>
              <option value="In Negotiation">In Negotiation</option>
              <option value="Settled">Settled</option>
              <option value="Closed">Closed / Paid</option>
            </select>
          </div>

          {/* Type Filter */}
          <div>
            <select
              value={typeFilter}
              onChange={(e) => setTypeFilter(e.target.value)}
              className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 bg-white text-slate-700"
            >
              <option value="">All Loan Types</option>
              <option value="Personal Loan">Personal Loan</option>
              <option value="Credit Card">Credit Card Debt</option>
              <option value="Home Loan">Home Mortgage</option>
              <option value="Auto Loan">Automobile Loan</option>
              <option value="Education Loan">Education Loan</option>
              <option value="Medical Loan">Medical Loan</option>
              <option value="Business Loan">Business Loan</option>
            </select>
          </div>

          {/* Sort */}
          <div className="flex gap-2">
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="w-full rounded-lg border border-slate-300 py-1.5 px-3 text-xs focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 bg-white text-slate-700"
            >
              <option value="outstanding_balance">Balance (Highest)</option>
              <option value="overdue_days">Delinquency (Days)</option>
              <option value="monthly_emi">Monthly EMI</option>
              <option value="lender_name">Lender Name</option>
            </select>
            <button
              onClick={() => setSortOrder(sortOrder === 'asc' ? 'desc' : 'asc')}
              className="rounded-lg border border-slate-300 px-3 py-1.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 transition-colors shrink-0"
              title="Toggle sort direction"
            >
              {sortOrder.toUpperCase()}
            </button>
          </div>
        </div>
      </Card>

      {/* Loans Table / Empty State */}
      {loading ? (
        <div className="flex h-64 items-center justify-center">
          <div className="h-7 w-7 animate-spin rounded-full border-4 border-teal-500 border-t-transparent" />
        </div>
      ) : loans.length === 0 ? (
        <EmptyState
          icon={<CreditCard className="h-8 w-8 text-teal-600" />}
          title="No Matching Loan Records Found"
          description={
            search || statusFilter || typeFilter
              ? 'Try modifying your search or filter parameters to find loans.'
              : 'Add your first debt facility to begin generating settlement offers, letters, and tracking financial recovery.'
          }
          actionLabel="Add New Loan"
          onAction={() => {
            setEditingLoan(null);
            setIsFormModalOpen(true);
          }}
        />
      ) : (
        <Card className="overflow-hidden p-0">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-slate-200 bg-slate-50/80 text-slate-500 uppercase tracking-wider font-semibold">
                <tr>
                  <th className="py-3 px-4">Lender / Facility</th>
                  <th className="py-3 px-3">Account Number</th>
                  <th className="py-3 px-3 text-right">Original</th>
                  <th className="py-3 px-3 text-right">Outstanding</th>
                  <th className="py-3 px-3 text-right">Monthly EMI</th>
                  <th className="py-3 px-3 text-center">Overdue</th>
                  <th className="py-3 px-3 text-center">Status</th>
                  <th className="py-3 px-4 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 font-medium">
                {loans.map((loan) => (
                  <tr key={loan.id} className="hover:bg-slate-50/75 transition-colors">
                    <td className="py-3.5 px-4">
                      <Link
                        to={`/loans/${loan.id}`}
                        className="font-bold text-slate-900 hover:text-teal-600 transition-colors block text-sm"
                      >
                        {loan.lender_name}
                      </Link>
                      <span className="text-[11px] text-slate-500">{loan.loan_type}</span>
                    </td>

                    <td className="py-3.5 px-3 font-mono text-slate-700 text-xs">
                      {loan.masked_account_reference}
                    </td>

                    <td className="py-3.5 px-3 text-right text-slate-500">
                      ${loan.original_amount.toLocaleString()}
                    </td>

                    <td className="py-3.5 px-3 text-right font-bold text-slate-900 text-sm">
                      ${loan.outstanding_balance.toLocaleString()}
                    </td>

                    <td className="py-3.5 px-3 text-right text-slate-800">
                      ${loan.monthly_emi.toLocaleString()}
                    </td>

                    <td className="py-3.5 px-3 text-center">
                      {loan.overdue_days > 0 ? (
                        <span className="font-bold text-rose-600 bg-rose-50 px-2 py-0.5 rounded-full border border-rose-200">
                          {loan.overdue_days}d
                        </span>
                      ) : (
                        <span className="text-emerald-600 font-medium">Current</span>
                      )}
                    </td>

                    <td className="py-3.5 px-3 text-center">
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

                    <td className="py-3.5 px-4 text-right">
                      <div className="flex items-center justify-end gap-1">
                        {/* Record Repayment Button */}
                        <button
                          onClick={() => {
                            setRepayingLoan(loan);
                            setIsRepayModalOpen(true);
                          }}
                          className="rounded-lg p-1.5 text-slate-500 hover:bg-emerald-50 hover:text-emerald-700 transition-colors"
                          title="Record Payment / Settlement"
                        >
                          <DollarSign className="h-4 w-4" />
                        </button>

                        {/* Edit Button */}
                        <button
                          onClick={() => {
                            setEditingLoan(loan);
                            setIsFormModalOpen(true);
                          }}
                          className="rounded-lg p-1.5 text-slate-500 hover:bg-slate-100 hover:text-slate-900 transition-colors"
                          title="Edit Loan Details"
                        >
                          <Edit2 className="h-4 w-4" />
                        </button>

                        {/* Delete Button */}
                        <button
                          onClick={() => {
                            setDeletingLoan(loan);
                            setIsDeleteModalOpen(true);
                          }}
                          className="rounded-lg p-1.5 text-slate-400 hover:bg-rose-50 hover:text-rose-600 transition-colors"
                          title="Delete Loan"
                        >
                          <Trash2 className="h-4 w-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </Card>
      )}

      {/* Add / Edit Form Modal */}
      <LoanFormModal
        isOpen={isFormModalOpen}
        onClose={() => {
          setIsFormModalOpen(false);
          setEditingLoan(null);
        }}
        onSave={handleCreateOrUpdate}
        initialData={editingLoan}
      />

      {/* Delete Confirmation Modal */}
      <LoanDeleteModal
        isOpen={isDeleteModalOpen}
        onClose={() => {
          setIsDeleteModalOpen(false);
          setDeletingLoan(null);
        }}
        onConfirm={handleDeleteConfirm}
        loan={deletingLoan}
        loading={deleteLoading}
      />

      {/* Record Repayment Modal */}
      <RecordRepaymentModal
        isOpen={isRepayModalOpen}
        onClose={() => {
          setIsRepayModalOpen(false);
          setRepayingLoan(null);
        }}
        onRecord={handleRecordPayment}
        loan={repayingLoan}
      />
    </div>
  );
};
