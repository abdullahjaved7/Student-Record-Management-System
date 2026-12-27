import { describe, expect, it } from "vitest";
import { performanceStatus, validateStudentInput } from "./validators";

describe("validateStudentInput", () => {
  it("accepts a valid student", () => {
    expect(validateStudentInput({ name: "Abdullah", age: "20", grade: "40" })).toBeNull();
  });

  it("rejects the same bounds as the domain rules", () => {
    expect(validateStudentInput({ name: " ", age: "20", grade: "40" })).toBe("Enter a valid name.");
    expect(validateStudentInput({ name: "Abdullah", age: "101", grade: "40" })).toBe("Age must be between 0 - 100");
    expect(validateStudentInput({ name: "Abdullah", age: "20", grade: "101" })).toBe("Grades must be between 0 - 100");
  });
});

describe("performanceStatus", () => {
  it("treats the pass mark as a pass", () => {
    expect(performanceStatus(39, 40)).toBe("Failed");
    expect(performanceStatus(40, 40)).toBe("Passed");
  });
});
