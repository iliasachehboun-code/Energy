export default function MetricCard({ title, value, description }) {
  return (
    <div className="bg-white p-4 rounded-lg shadow-md text-center">
      <h3 className="text-lg font-semibold text-gray-700">{title}</h3>
      <p className="text-3xl font-bold text-blue-600 mt-2">{value}</p>
      <p className="text-sm text-gray-500">{description}</p>
    </div>
  );
}
