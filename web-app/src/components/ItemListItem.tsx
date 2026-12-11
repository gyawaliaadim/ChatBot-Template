"use client";

import React from "react";
import { Button } from "./ui/button";
import { useNavigation } from "@/store/NavigationContext";
import { X } from "lucide-react";
import { useQueryClient } from "@tanstack/react-query";
import { deleteITEMFromAPI } from "@/lib/api";

type ItemListItemProps = {
  itemName: string;
  item_id: string;
};

const ItemListItem = ({ itemName, item_id }: ItemListItemProps) => {
  const { navigate } = useNavigation();
  const queryClient = useQueryClient();

  const handleDelete = async (e: React.MouseEvent) => {

    e.stopPropagation(); // prevent navigation click
  let decision = confirm("Delete this ITEM?")
  if (!decision) return;
    await deleteITEMFromAPI(item_id);

    // refresh sidebar list
    queryClient.invalidateQueries({ queryKey: ["items"] });
  };

  return (
    <div className="flex items-center w-full gap-1">
  {/* MAIN BUTTON */}
  <Button
    variant="outline"
    className="flex-1 cursor-pointer justify-start hover:bg-blue-600 hover:text-white transition"
    onClick={() => navigate(`/dashboard/${item_id}`)}
  >
    <span className="truncate">{itemName}</span>
  </Button>

  {/* SEPARATOR (optional visual divider) */}
  <span className="text-gray-500">|</span>

  {/* DELETE BUTTON */}
  <Button
    variant="outline"
    className="px-2 cursor-pointer hover:bg-red-600 hover:text-white transition"
    onClick={(e) => handleDelete(e)}
  >
    ✕
  </Button>
</div>
  );
};

export default ItemListItem;