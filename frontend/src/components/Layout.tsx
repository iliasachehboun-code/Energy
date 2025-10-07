import { NavLink, Outlet } from "react-router-dom";
import { LayoutDashboard, Brain, FileText } from "lucide-react";
import { cn } from "@/lib/utils";

const navigation = [
  { name: "Dashboard", path: "/", icon: LayoutDashboard },
  { name: "Agents", path: "/agents", icon: Brain },
  { name: "Reports", path: "/reports", icon: FileText },
];

export const Layout = () => {
  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b border-border bg-card/50 backdrop-blur-sm sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="h-10 w-10 rounded-lg bg-gradient-to-br from-primary to-primary/70 flex items-center justify-center shadow-lg shadow-primary/20">
                <span className="text-xl font-bold text-primary-foreground">K</span>
              </div>
              <div>
                <h1 className="text-xl font-bold text-foreground">Kemiwatt</h1>
                <p className="text-xs text-muted-foreground">Microgrid AI Module</p>
              </div>
            </div>
            
            <nav className="flex gap-1">
              {navigation.map((item) => (
                <NavLink
                  key={item.path}
                  to={item.path}
                  end={item.path === "/"}
                  className={({ isActive }) =>
                    cn(
                      "flex items-center gap-2 px-4 py-2 rounded-lg transition-all duration-200",
                      isActive
                        ? "bg-primary text-primary-foreground shadow-lg shadow-primary/20"
                        : "text-muted-foreground hover:text-foreground hover:bg-secondary/50"
                    )
                  }
                >
                  <item.icon className="h-4 w-4" />
                  <span className="font-medium hidden sm:inline">{item.name}</span>
                </NavLink>
              ))}
            </nav>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-6">
        <Outlet />
      </main>
    </div>
  );
};
