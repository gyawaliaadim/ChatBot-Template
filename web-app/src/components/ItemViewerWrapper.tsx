"use client"

import dynamic from "next/dynamic"
import React from 'react'

const ItemViewer = dynamic(() => import("@/components/ItemViewer"), {
  ssr: false,
});


type ItemViewerWrapperProp = {
  item_id: string;
};

const ItemViewerWrapper = ({item_id}:ItemViewerWrapperProp) => {
  return (<>
    <ItemViewer
    item_id={item_id}
    />
  </>
  )
}

export default ItemViewerWrapper