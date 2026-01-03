import { useEffect, useState } from "react";

function App() {
  const [products, setProducts] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:5000/api/project")
      .then(res => res.json())
      .then(data => setProducts(data));
  }, []);

  return (
    <div style={{ padding: 20, fontFamily: "Arial" }}>
      <h2>Xtago Product Preview</h2>

      {products.map((p, i) => (
        <div key={i} style={{ border: "1px solid #ccc", marginBottom: 10, padding: 10 }}>
          <p><b>Original:</b> {p.original_name}</p>
          <p><b>Cleaned:</b> {p.cleaned_name}</p>
          <p><b>Brand:</b> {p.brand}</p>
        </div>
      ))}
    </div>
  );
}

export default App;
