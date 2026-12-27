export function validateStudentInput(input: { name: string; age: string; grade: string }): string | null {
  if (!input.name.trim()) return "Enter a valid name.";
  if (input.name.trim().length > 200) return "Name must be 200 characters or fewer.";
  if (!/^\d+$/.test(input.age.trim())) return "Age must be a whole number.";
  const age = Number(input.age);
  if (age < 0 || age > 100) return "Age must be between 0 - 100";
  if (!/^\d+(\.\d+)?$/.test(input.grade.trim())) return "Grades must be a number.";
  const grade = Number(input.grade);
  if (grade < 0 || grade > 100) return "Grades must be between 0 - 100";
  return null;
}

export function performanceStatus(grade: number, passingGrade: number): "Passed" | "Failed" {
  return grade >= passingGrade ? "Passed" : "Failed";
}
