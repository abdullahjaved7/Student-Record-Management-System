export type Role = "admin" | "teacher";

export type User = {
  id: number;
  email: string;
  full_name: string;
  role: Role;
  is_active: boolean;
  created_at: string;
};

export type Student = {
  id: number;
  name: string;
  age: number;
  grade: number;
  passed: boolean;
  created_at: string;
  updated_at: string;
};

export type StudentPage = {
  items: Student[];
  total: number;
  page: number;
  page_size: number;
  pages: number;
  passing_grade: number;
};

export type Analytics = {
  total: number;
  passed: number;
  failed: number;
  pass_rate: number;
  fail_rate: number;
  average_grade: number;
  highest_grade: number | null;
  lowest_grade: number | null;
  passing_grade: number;
  top_student: Student | null;
  bottom_student: Student | null;
  highest_grade_students: Student[];
  lowest_grade_students: Student[];
  distribution: { label: string; count: number }[];
  insights: string[];
};

export type ImportResult = {
  created: number;
  skipped: { row: number; message: string }[];
};
