import { expect, test } from "@playwright/test";

const email = process.env.E2E_EMAIL ?? "admin@example.com";
const password = process.env.E2E_PASSWORD ?? "ChangeMeNow1";

async function signIn(page: import("@playwright/test").Page) {
  await page.goto("/login");
  await page.getByLabel("Email").fill(email);
  await page.getByLabel("Password").fill(password);
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page.getByRole("heading", { name: "Dashboard" })).toBeVisible();
}

test("administrator can sign in and open the student list", async ({ page }) => {
  await signIn(page);
  await page.getByRole("link", { name: "Students" }).click();
  await expect(page.getByRole("heading", { name: "Students" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Export CSV" })).toBeVisible();
});

test("delete asks for confirmation and can be cancelled", async ({ page }) => {
  await signIn(page);
  const studentName = `E2E Student ${Date.now()}`;
  await page.goto("/students/new");
  await page.getByLabel("Full name").fill(studentName);
  await page.getByLabel("Age").fill("21");
  await page.getByLabel("Grade").fill("66");
  await page.getByRole("button", { name: "Register student" }).click();
  await expect(page.getByRole("heading", { name: studentName })).toBeVisible();

  await page.getByRole("button", { name: "Delete" }).click();
  await expect(page.getByRole("dialog")).toBeVisible();
  await expect(page.getByRole("heading", { name: "Delete this student?" })).toBeVisible();
  await page.getByRole("button", { name: "Cancel" }).click();
  await expect(page.getByRole("dialog")).toHaveCount(0);
  await expect(page.getByRole("heading", { name: studentName })).toBeVisible();

  await page.getByRole("button", { name: "Delete" }).click();
  await page.getByRole("button", { name: "Delete student" }).click();
  await expect(page.getByRole("heading", { name: "Students" })).toBeVisible();
  await page.getByLabel("ID or exact name").fill(studentName);
  await page.getByRole("button", { name: "Apply search" }).click();
  await expect(page.getByText("No matching students")).toBeVisible();
});
