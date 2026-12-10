// Visual QA sample for TypeScript syntax & semantic highlighting
import { readFileSync } from "node:fs";

const MAX_ITEMS = 50;
const PATTERN = /^qamari-[a-z0-9]+$/i;

export interface ThemeMeta {
  readonly id: string;
  label: string;
  italic: boolean;
}

export class ThemeRegistry {
  private readonly items: Map<string, ThemeMeta> = new Map();

  constructor(private readonly sourceDir: string) {}

  public register(meta: ThemeMeta): boolean {
    if (!PATTERN.test(meta.id) || this.items.size >= MAX_ITEMS) {
      return false;
    }
    this.items.set(meta.id, meta);
    return true;
  }

  public loadRaw(fileName: string): string {
    return readFileSync(`${this.sourceDir}/${fileName}`, "utf-8");
  }
}
