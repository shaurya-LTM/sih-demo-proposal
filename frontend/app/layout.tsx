import type { Metadata } from "next";
import 'leaflet/dist/leaflet.css';
import { ThemeProvider } from "@/components/theme-provider";

export const metadata: Metadata = {
  title: "SIH26092 - Decision Support Platform",
  description: "AI-powered decision support with financial, geospatial, and scheme intelligence",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <ThemeProvider defaultTheme="light" storageKey="sih26092-theme">
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}
