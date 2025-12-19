import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";
import "katex/dist/katex.min.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "Calculus Calculator | Derivatives & Integrals",
  description: "A powerful symbolic mathematics calculator for computing derivatives, integrals, limits, and Taylor series with step-by-step solutions.",
  keywords: ["calculus", "derivative", "integral", "calculator", "math", "symbolic", "LaTeX"],
  authors: [{ name: "Calculator Team" }],
  openGraph: {
    title: "Calculus Calculator",
    description: "Symbolic derivatives, integrals, and more with step-by-step solutions",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${geistSans.variable} ${geistMono.variable} antialiased`}>
        {children}
      </body>
    </html>
  );
}
