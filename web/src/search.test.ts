import { expect, test } from "vitest";
import { matches } from "./search";

test("matches ignores case", () => expect(matches("APP", "apple")).toBe(true));
