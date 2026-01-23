-- Migration: Add image variant storage paths
-- Description: Adds columns for thumbnail and compressed image variants
-- Date: 2026-01-11

-- Add columns for image variants
ALTER TABLE images 
ADD COLUMN IF NOT EXISTS storage_path_thumb VARCHAR(500),
ADD COLUMN IF NOT EXISTS storage_path_compressed VARCHAR(500);

-- Add comment for documentation
COMMENT ON COLUMN images.storage_path_thumb IS 'Storage path for 150x150 thumbnail image';
COMMENT ON COLUMN images.storage_path_compressed IS 'Storage path for 600x600 compressed image';

-- Verify the migration
-- SELECT column_name, data_type, is_nullable 
-- FROM information_schema.columns 
-- WHERE table_name = 'images' 
-- ORDER BY ordinal_position;
