import MiddlePanel from '@/components/MiddlePanel';
import RightPanel from '@/components/RightPanel';
import React from 'react'

type Props = {
  params: {
    item_id: string;
  };
};

export default async function Page({ params }: Props) {
  const { item_id } = await params;
    // console.log(params)
  return (
    <div className='flex w-full'>
      <div
      className='w-full'
      >

    <MiddlePanel
      
    item_id={item_id}
    />
    </div>
     <div
        className="w-[60%]"
      >
        
        <RightPanel
        item_id={item_id}
        />

      </div>
    </div>
  );
}
