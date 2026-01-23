-- Migration: Add invite code system for controlled report submission
-- Date: 2026-01-12

-- Drop existing table if it exists (for clean migration)
DROP TABLE IF EXISTS code_usage CASCADE;
DROP TABLE IF EXISTS invite_codes CASCADE;

-- Create invite_codes table
CREATE TABLE invite_codes (
    code VARCHAR(10) PRIMARY KEY,
    created_by VARCHAR(255) NOT NULL,
    assigned_to VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    reports_used INTEGER NOT NULL DEFAULT 0,
    max_reports INTEGER NOT NULL DEFAULT 10,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    first_used_at TIMESTAMPTZ,
    last_used_at TIMESTAMPTZ
);

-- Create code_usage tracking table
CREATE TABLE code_usage (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    code VARCHAR(10) NOT NULL REFERENCES invite_codes(code) ON DELETE CASCADE,
    person_id UUID NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    used_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Create indexes for performance
CREATE INDEX IF NOT EXISTS idx_invite_codes_active ON invite_codes(code, is_active);
CREATE INDEX IF NOT EXISTS idx_invite_codes_assigned ON invite_codes(assigned_to);
CREATE INDEX IF NOT EXISTS idx_code_usage_code ON code_usage(code);
CREATE INDEX IF NOT EXISTS idx_code_usage_person ON code_usage(person_id);

-- Insert sample codes for testing (optional - remove in production)
-- INSERT INTO invite_codes (code, created_by, assigned_to, phone) 
-- VALUES 
--     ('TEST-00001', 'admin', 'Test Organization', '+249123456789'),
--     ('DEMO-00002', 'admin', 'Demo User', '+249987654321');
