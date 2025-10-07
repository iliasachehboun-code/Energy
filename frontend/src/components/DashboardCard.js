export default function DashboardCard({ title, children }) {
  return (
    <div className="bg-white p-5 rounded-xl shadow-md border border-gray-100">
      <h2 className="font-bold text-gray-800 mb-4">{title}</h2>
      {children}
    </div>
  );
}
