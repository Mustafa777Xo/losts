


SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;


CREATE SCHEMA IF NOT EXISTS "public";

CREATE SCHEMA IF NOT EXISTS "extensions";
CREATE EXTENSION IF NOT EXISTS "vector" WITH SCHEMA "extensions";


ALTER SCHEMA "public" OWNER TO "pg_database_owner";


COMMENT ON SCHEMA "public" IS 'standard public schema';



CREATE TYPE "public"."gender" AS ENUM (
    'MALE',
    'FEMALE'
);


ALTER TYPE "public"."gender" OWNER TO "postgres";


CREATE TYPE "public"."persontype" AS ENUM (
    'MISSING',
    'FOUND'
);


ALTER TYPE "public"."persontype" OWNER TO "postgres";

SET default_tablespace = '';

SET default_table_access_method = "heap";


CREATE TABLE IF NOT EXISTS "public"."candidate_matches" (
    "id" "uuid" NOT NULL,
    "source_person_id" "uuid" NOT NULL,
    "target_person_id" "uuid" NOT NULL,
    "similarity_score" double precision NOT NULL,
    "created_at" timestamp with time zone DEFAULT "now"() NOT NULL
);


ALTER TABLE "public"."candidate_matches" OWNER TO "postgres";


CREATE TABLE IF NOT EXISTS "public"."code_usage" (
    "id" "uuid" DEFAULT "gen_random_uuid"() NOT NULL,
    "code" character varying(10) NOT NULL,
    "person_id" "uuid" NOT NULL,
    "used_at" timestamp with time zone DEFAULT "now"() NOT NULL
);


ALTER TABLE "public"."code_usage" OWNER TO "postgres";


CREATE TABLE IF NOT EXISTS "public"."embeddings" (
    "id" "uuid" NOT NULL,
    "image_id" "uuid" NOT NULL,
    "vector" "extensions"."vector"(512) NOT NULL,
    "created_at" timestamp with time zone DEFAULT "now"() NOT NULL
);


ALTER TABLE "public"."embeddings" OWNER TO "postgres";


CREATE TABLE IF NOT EXISTS "public"."images" (
    "id" "uuid" NOT NULL,
    "person_id" "uuid" NOT NULL,
    "storage_path" character varying(500) NOT NULL,
    "original_filename" character varying(255),
    "created_at" timestamp with time zone DEFAULT "now"() NOT NULL,
    "storage_path_thumb" character varying(500),
    "storage_path_compressed" character varying(500)
);


ALTER TABLE "public"."images" OWNER TO "postgres";


COMMENT ON COLUMN "public"."images"."storage_path_thumb" IS 'Storage path for 150x150 thumbnail image';



COMMENT ON COLUMN "public"."images"."storage_path_compressed" IS 'Storage path for 600x600 compressed image';



CREATE TABLE IF NOT EXISTS "public"."invite_codes" (
    "code" character varying(10) NOT NULL,
    "created_by" character varying(255) NOT NULL,
    "assigned_to" character varying(255) NOT NULL,
    "phone" character varying(20),
    "reports_used" integer DEFAULT 0 NOT NULL,
    "max_reports" integer DEFAULT 10 NOT NULL,
    "is_active" boolean DEFAULT true NOT NULL,
    "created_at" timestamp with time zone DEFAULT "now"() NOT NULL,
    "first_used_at" timestamp with time zone,
    "last_used_at" timestamp with time zone
);


ALTER TABLE "public"."invite_codes" OWNER TO "postgres";


CREATE TABLE IF NOT EXISTS "public"."persons" (
    "id" "uuid" NOT NULL,
    "type" "public"."persontype" NOT NULL,
    "name" character varying(255),
    "gender" "public"."gender" NOT NULL,
    "age_min" integer,
    "age_max" integer,
    "city" character varying(100) NOT NULL,
    "description" "text",
    "reporter_name" character varying(255) NOT NULL,
    "reporter_phone" character varying(50) NOT NULL,
    "reporter_email" character varying(255),
    "created_at" timestamp with time zone DEFAULT "now"() NOT NULL,
    "updated_at" timestamp with time zone DEFAULT "now"() NOT NULL,
    "event_at" timestamp with time zone,
    "event_location" character varying(255),
    "current_status" character varying(100)
);


ALTER TABLE "public"."persons" OWNER TO "postgres";


ALTER TABLE ONLY "public"."candidate_matches"
    ADD CONSTRAINT "candidate_matches_pkey" PRIMARY KEY ("id");



ALTER TABLE ONLY "public"."code_usage"
    ADD CONSTRAINT "code_usage_pkey" PRIMARY KEY ("id");



ALTER TABLE ONLY "public"."embeddings"
    ADD CONSTRAINT "embeddings_image_id_key" UNIQUE ("image_id");



ALTER TABLE ONLY "public"."embeddings"
    ADD CONSTRAINT "embeddings_pkey" PRIMARY KEY ("id");



ALTER TABLE ONLY "public"."images"
    ADD CONSTRAINT "images_pkey" PRIMARY KEY ("id");



ALTER TABLE ONLY "public"."invite_codes"
    ADD CONSTRAINT "invite_codes_pkey" PRIMARY KEY ("code");



ALTER TABLE ONLY "public"."persons"
    ADD CONSTRAINT "persons_pkey" PRIMARY KEY ("id");



CREATE INDEX "idx_code_usage_code" ON "public"."code_usage" USING "btree" ("code");



CREATE INDEX "idx_code_usage_person" ON "public"."code_usage" USING "btree" ("person_id");



CREATE INDEX "idx_invite_codes_active" ON "public"."invite_codes" USING "btree" ("code", "is_active");



CREATE INDEX "idx_invite_codes_assigned" ON "public"."invite_codes" USING "btree" ("assigned_to");



ALTER TABLE ONLY "public"."candidate_matches"
    ADD CONSTRAINT "candidate_matches_source_person_id_fkey" FOREIGN KEY ("source_person_id") REFERENCES "public"."persons"("id") ON DELETE CASCADE;



ALTER TABLE ONLY "public"."candidate_matches"
    ADD CONSTRAINT "candidate_matches_target_person_id_fkey" FOREIGN KEY ("target_person_id") REFERENCES "public"."persons"("id") ON DELETE CASCADE;



ALTER TABLE ONLY "public"."code_usage"
    ADD CONSTRAINT "code_usage_code_fkey" FOREIGN KEY ("code") REFERENCES "public"."invite_codes"("code") ON DELETE CASCADE;



ALTER TABLE ONLY "public"."code_usage"
    ADD CONSTRAINT "code_usage_person_id_fkey" FOREIGN KEY ("person_id") REFERENCES "public"."persons"("id") ON DELETE CASCADE;



ALTER TABLE ONLY "public"."embeddings"
    ADD CONSTRAINT "embeddings_image_id_fkey" FOREIGN KEY ("image_id") REFERENCES "public"."images"("id") ON DELETE CASCADE;



ALTER TABLE ONLY "public"."images"
    ADD CONSTRAINT "images_person_id_fkey" FOREIGN KEY ("person_id") REFERENCES "public"."persons"("id") ON DELETE CASCADE;



GRANT USAGE ON SCHEMA "public" TO "postgres";
GRANT USAGE ON SCHEMA "public" TO "anon";
GRANT USAGE ON SCHEMA "public" TO "authenticated";
GRANT USAGE ON SCHEMA "public" TO "service_role";



GRANT ALL ON TABLE "public"."candidate_matches" TO "anon";
GRANT ALL ON TABLE "public"."candidate_matches" TO "authenticated";
GRANT ALL ON TABLE "public"."candidate_matches" TO "service_role";



GRANT ALL ON TABLE "public"."code_usage" TO "anon";
GRANT ALL ON TABLE "public"."code_usage" TO "authenticated";
GRANT ALL ON TABLE "public"."code_usage" TO "service_role";



GRANT ALL ON TABLE "public"."embeddings" TO "anon";
GRANT ALL ON TABLE "public"."embeddings" TO "authenticated";
GRANT ALL ON TABLE "public"."embeddings" TO "service_role";



GRANT ALL ON TABLE "public"."images" TO "anon";
GRANT ALL ON TABLE "public"."images" TO "authenticated";
GRANT ALL ON TABLE "public"."images" TO "service_role";



GRANT ALL ON TABLE "public"."invite_codes" TO "anon";
GRANT ALL ON TABLE "public"."invite_codes" TO "authenticated";
GRANT ALL ON TABLE "public"."invite_codes" TO "service_role";



GRANT ALL ON TABLE "public"."persons" TO "anon";
GRANT ALL ON TABLE "public"."persons" TO "authenticated";
GRANT ALL ON TABLE "public"."persons" TO "service_role";



ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON SEQUENCES TO "postgres";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON SEQUENCES TO "anon";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON SEQUENCES TO "authenticated";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON SEQUENCES TO "service_role";






ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON FUNCTIONS TO "postgres";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON FUNCTIONS TO "anon";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON FUNCTIONS TO "authenticated";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON FUNCTIONS TO "service_role";






ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON TABLES TO "postgres";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON TABLES TO "anon";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON TABLES TO "authenticated";
ALTER DEFAULT PRIVILEGES FOR ROLE "postgres" IN SCHEMA "public" GRANT ALL ON TABLES TO "service_role";






