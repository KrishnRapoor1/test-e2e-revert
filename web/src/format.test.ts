import { expect, test } from "vitest";
import { money } from "./format";

test("money", () => expect(money(1234)).toBe("$12.34"));
