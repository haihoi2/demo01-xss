import React, { useEffect, useState } from 'react';

function App() {
  const [comments, setComments] = useState([]);
  const [input, setInput] = useState("");

  const loadComments = () => {
    fetch('http://localhost:8000/comments', {
      headers: {
        'Authorization': 'Bearer DEMO-TOKEN-123'
      }
    })
      .then(res => res.json())
      .then(setComments);
  };

  const sendComment = () => {
    fetch('http://localhost:8000/comments', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ user: "User1", text: input })
    }).then(loadComments);
  };

  return (
    <div style={{ padding: '20px' }}>
      <h1>SOP - Bulletin Board</h1>
      <input onChange={(e) => setInput(e.target.value)} placeholder="Nhập bình luận..." />
      <button onClick={sendComment}>Gửi</button>
      
      <hr />
      {comments.map((c, i) => (
        <div key={i} style={{ borderBottom: '1px solid #ccc' }}>
          <b>{c.user}:</b>
          {/* LỖI CHÍ THỬ: Cho phép render HTML trực tiếp */}
          <div dangerouslySetInnerHTML={{ __html: c.text }} />
        </div>
      ))}
    </div>
  );
}
export default App;