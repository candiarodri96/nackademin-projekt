import { useState } from 'react'

export default function Create() {
  const [title, setTitle] = useState("")
  const [body, setBody] = useState()
  const [author, setAuthor] = useState()

  return (
    <div className="mx-auto text-center max-w-100">

      <h2 className="text-[20px] text-[#f1356d] mb-7.5">Add a New Blog</h2>

      <form>
        <label className="block text-left">Blog Title:</label>
        <input
          type="text"
          required
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          className="w-full px-2.5 py-1.5 my-2.5 border border-[#ddd] box-border block"
        />

        <label className="block text-left">Blog Body:</label>
        <textarea
          required
          value={body}
          onChange={(e) => setBody(e.target.value)}
          className="w-full px-2.5 py-1.5 my-2.5 border border-[#543131] box-border block"
        />

        <label className="block text-left">Blog Author:</label>
        <select onChange={(e) => setAuthor(e.target.value)} value={author} className="w-full px-2.5 py-1.5 my-2.5 border border-[#8d5252] box-border block">
          <option value="mario">mario</option>
          <option value="yoshi">yoshi</option>
        </select>

        <button className="bg-[#f1356d] text-white border-0 p-2 rounded-lg cursor-pointer">
          Add Blog
        </button>

        <p>{title}</p>
        <p>{body}</p>
        <p>{author}</p>

      </form>

    </div>
  )
}