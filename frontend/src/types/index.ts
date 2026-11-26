export interface User {
  id: number;
  email: string;
  full_name: string;
  phone?: string;
  monthly_income: number;
  essential_expenses: number;
  current_savings: number;
  created_at?: string;
}

export interface Loan {
  id: number;
  user_id: number;
  lender_name: string;
  loan_type: string;
  account_reference: string;
  masked_account_reference: string;
  original_amount: number;
  outstanding_balance: number;
  monthly_emi: number;
  interest_rate: number;
  overdue_days: number;
  missed_installments_amount: number;
  start_date?: string;
  next_due_date?: string;
  status: string;
  notes?: string;
  created_at?: string;
  updated_at?: string;
}

export interface LoanSummaryStats {
  total_outstanding: number;
  total_monthly_emi: number;
  total_loans: number;
  active_loans_count: number;
  overdue_loans_count: number;
  critical_loans_count: number;
  settled_loans_count: number;
}

export interface ScenarioDetail {
  id: string;
  name: string;
  target_lender_profile: string;
  offer_amount: number;
  offer_percentage: number;
  potential_reduction: number;
  repayment_structure: string;
  installment_months: number;
  installment_amount?: number;
  feasibility_rating: string;
  pros: string[];
  cons: string[];
  credit_score_impact: string;
  recommended_context: string;
}

export interface CalculatedMetrics {
  monthly_surplus: number;
  emi_to_income_ratio: number;
  debt_to_income_ratio: number;
  affordable_settlement_min: number;
  affordable_settlement_max: number;
  recommended_emergency_buffer: number;
  effective_available_savings: number;
  settlement_percentage: number;
  potential_reduction: number;
  stress_level: 'Low' | 'Moderate' | 'High' | 'Critical';
  stress_score: number;
  stress_factors: string[];
}

export interface AIGuidance {
  executive_summary: string;
  personalized_strategy: string[];
  lender_talking_points: string[];
  recommended_action_plan: string[];
  questions_to_ask_lender: string[];
  is_ai_generated: boolean;
  ai_disclaimer: string;
}

export interface SettlementAnalysisResponse {
  id?: number;
  loan_id?: number;
  input_snapshot: {
    lender_name?: string;
    loan_type?: string;
    account_reference?: string;
    current_outstanding: number;
    monthly_income: number;
    essential_expenses: number;
    total_monthly_emi: number;
    other_debt_payments: number;
    current_savings: number;
    overdue_days: number;
    proposed_repayment_capacity: number;
    borrower_hardship_reason?: string;
    expected_income_changes?: string;
  };
  metrics: CalculatedMetrics;
  scenarios: ScenarioDetail[];
  guidance: AIGuidance;
  created_at?: string;
}

export interface DocumentVersion {
  id: number;
  version_number: number;
  subject: string;
  content: string;
  change_summary?: string;
  created_at?: string;
}

export interface NegotiationDocument {
  id: number;
  loan_id?: number;
  document_type: string;
  tone: string;
  subject: string;
  content: string;
  version: number;
  input_snapshot: any;
  created_at?: string;
  updated_at?: string;
  versions?: DocumentVersion[];
}

export interface RepaymentRecord {
  id: number;
  loan_id: number;
  lender_name?: string;
  loan_type?: string;
  payment_type: string;
  amount_paid: number;
  payment_date: string;
  reference_number?: string;
  notes?: string;
  remaining_balance_after: number;
  created_at?: string;
}

export interface DashboardSummary {
  total_debt: number;
  total_monthly_emi: number;
  monthly_income: number;
  essential_expenses: number;
  monthly_surplus: number;
  emi_to_income_ratio: number;
  debt_to_income_ratio: number;
  active_loans_count: number;
  overdue_loans_count: number;
  critical_loans_count: number;
  settled_loans_count: number;
  stress_level: 'Low' | 'Moderate' | 'High' | 'Critical';
  stress_score: number;
  total_saved_negotiations: number;
  total_analyses_run: number;
  total_settlement_savings_recorded: number;
}

export interface DashboardCharts {
  debt_by_lender: {
    name: string;
    amount: number;
    percentage: number;
    color?: string;
  }[];
  emi_distribution: {
    name: string;
    emi: number;
    percentage: number;
  }[];
  income_vs_obligations: {
    income: number;
    essential_expenses: number;
    monthly_emi: number;
    monthly_surplus: number;
  };
  recovery_timeline: {
    date: string;
    amount: number;
    type: string;
    remaining: number;
  }[];
}
