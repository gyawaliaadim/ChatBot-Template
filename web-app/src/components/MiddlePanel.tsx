import React from 'react'
import ItemListItem from "@/components/ItemListItem"
import ItemViewerWrapper from './ItemViewerWrapper'

type MiddlePanelProp = {
  item_id: string;
};

const MiddlePanel = ({item_id}:MiddlePanelProp) => {
  return (
    <div className='h-screen overflow-y-auto'>
    {/* <ItemViewerWrapper
    item_id={item_id}
    /> */}
    {item_id}
    </div>
  )
}

export default MiddlePanel