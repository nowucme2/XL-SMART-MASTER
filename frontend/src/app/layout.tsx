import "./globals.css";
import type { Metadata } from "next";
export const metadata: Metadata = { title: "PCI DSS Assessment Platform", description: "Enterprise firewall configuration review management" };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
