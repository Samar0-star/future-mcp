import { Request, Response, NextFunction } from 'express';

/**
 * Validates document or resource ID to prevent path traversal, injection, or shell exploits.
 * OWASP Top 10 Path Traversal & Injection Prevention.
 */
export function validateId(id: string): boolean {
  if (!id || typeof id !== 'string') return false;
  if (id.length > 120) return false;
  // Disallow any path traversal characters (/, \, ..) or null bytes
  if (id.includes('..') || id.includes('/') || id.includes('\\') || id.includes('\0')) {
    return false;
  }
  // Allow alphanumeric, underscores, hyphens, and dots
  const validIdRegex = /^[a-zA-Z0-9_\-\.]+$/;
  return validIdRegex.test(id);
}

/**
 * Sanitizes generic user input string
 */
export function sanitizeString(input: unknown, maxLength = 1000): string {
  if (typeof input !== 'string') return '';
  return input
    .replace(/\0/g, '') // remove null bytes
    .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/g, '') // remove ASCII control characters
    .trim()
    .slice(0, maxLength);
}

/**
 * Checks for prototype pollution keys in an object
 */
export function hasPrototypePollution(obj: unknown): boolean {
  if (!obj || typeof obj !== 'object') return false;
  const keys = Object.keys(obj);
  for (const key of keys) {
    if (key === '__proto__' || key === 'constructor' || key === 'prototype') {
      return true;
    }
    const val = (obj as Record<string, unknown>)[key];
    if (val && typeof val === 'object' && hasPrototypePollution(val)) {
      return true;
    }
  }
  return false;
}

/**
 * OWASP standard HTTP security headers middleware
 */
export function securityHeadersMiddleware(_req: Request, res: Response, next: NextFunction): void {
  // Prevent MIME-type sniffing
  res.setHeader('X-Content-Type-Options', 'nosniff');
  // Prevent clickjacking
  res.setHeader('X-Frame-Options', 'SAMEORIGIN');
  // Legacy XSS filter activation
  res.setHeader('X-XSS-Protection', '1; mode=block');
  // Referrer policy
  res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
  // Content Security Policy: robust, allows local assets and inline KaTeX styles
  res.setHeader(
    'Content-Security-Policy',
    "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; font-src 'self' data: https://cdn.jsdelivr.net; img-src 'self' data: https:;"
  );
  next();
}
