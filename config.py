"""Application configuration."""

# Secret key used for JWT signing
SECRET_KEY = "hardcoded-jwt-secret-key-abc123xyz"

# Notification webhook (should be in env vars)
NOTIFICATION_WEBHOOK = "https://hooks.slack.com/services/t0abc1defg/b0hij2klmn/0pqrstuvwxyz12345"

# GitHub personal access token
GITHUB_TOKEN = "ghp_16C7e42F292c6912E169C2a5A0ea212aEC0bD1"

# Database
DATABASE_URL = "postgresql://admin:SuperSecret123!@localhost:5432/appdb"
