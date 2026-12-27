import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { StatusBadge } from "./ui";

describe("StatusBadge", () => {
  it("shows Passed for a passing student", () => {
    render(<StatusBadge passed />);
    expect(screen.getByText("Passed")).toBeInTheDocument();
  });

  it("shows Failed for a failing student", () => {
    render(<StatusBadge passed={false} />);
    expect(screen.getByText("Failed")).toBeInTheDocument();
  });
});
