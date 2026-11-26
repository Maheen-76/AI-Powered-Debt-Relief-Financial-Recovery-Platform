from app.schemas.auth import (
    UserRegisterRequest,
    UserLoginRequest,
    UserResponse,
    TokenResponse,
    ProfileUpdateRequest,
    ChangePasswordRequest
)
from app.schemas.loan import (
    LoanCreate,
    LoanUpdate,
    LoanResponse,
    LoanSummaryStats
)
from app.schemas.analysis import (
    SettlementInput,
    SettlementAnalysisResponse,
    ScenarioDetail,
    CalculatedMetrics,
    AIGuidance
)
from app.schemas.negotiation import (
    NegotiationGenerateRequest,
    NegotiationDocumentResponse,
    NegotiationDocumentUpdate,
    DocumentVersionResponse
)
from app.schemas.repayment import (
    RepaymentCreate,
    RepaymentResponse
)
from app.schemas.dashboard import (
    DashboardSummary,
    DashboardCharts,
    LenderDistribution,
    EMIDistribution,
    IncomeVsObligations
)

__all__ = [
    "UserRegisterRequest",
    "UserLoginRequest",
    "UserResponse",
    "TokenResponse",
    "ProfileUpdateRequest",
    "ChangePasswordRequest",
    "LoanCreate",
    "LoanUpdate",
    "LoanResponse",
    "LoanSummaryStats",
    "SettlementInput",
    "SettlementAnalysisResponse",
    "ScenarioDetail",
    "CalculatedMetrics",
    "AIGuidance",
    "NegotiationGenerateRequest",
    "NegotiationDocumentResponse",
    "NegotiationDocumentUpdate",
    "DocumentVersionResponse",
    "RepaymentCreate",
    "RepaymentResponse",
    "DashboardSummary",
    "DashboardCharts",
    "LenderDistribution",
    "EMIDistribution",
    "IncomeVsObligations"
]
