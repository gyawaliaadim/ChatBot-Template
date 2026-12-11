export async function fetchITEMsFromAPI() {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/v1/items/`,
    { cache: "no-store" } // always fresh
  );

  if (!res.ok) {
    throw new Error("Failed to fetch ITEMs");
  }

  return res.json();
}

export async function uploadITEMsFROMAPI(formdata: FormData) {


  const res = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/v1/items/`, {
    method: "POST",
    body: formdata,
  })
  return res.json();
}

export const deleteITEMFromAPI = async (item_id: string) => {
  const res = await fetch(`${process.env.NEXT_PUBLIC_API_BASE_URL}/v1/items/${item_id}/`, {
    method: "DELETE",
  });

  if (!res.ok) {
    const error = await res.json().catch(() => null);
    throw new Error(error?.detail || "Failed to delete ITEM");
  }

  return await res.json();
};

// lib/api.ts
export const fetchChatMessages = async (item_id: string) => {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/v1/chat/${item_id}/`
  );

  if (!res.ok) {
    throw new Error("Failed to fetch chat messages");
  }
  let response = res.json();
  return response;
};


export const sendQuestion = async (item_id: string, question: string) => {
  const res = await fetch(
    `${process.env.NEXT_PUBLIC_API_BASE_URL}/v1/chat/`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        item_id,
        question,
      }),
    }
  );

  if (!res.ok) {
    throw new Error("Failed to send question");
  }

  return res.json();
};