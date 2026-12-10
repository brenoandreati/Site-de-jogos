import React from 'react';
import {Composition} from 'remotion';
import {Talis} from './Talis';
import {JP} from './JP';
const meta = ({props}: any) => ({durationInFrames: Math.round(props.dur * 30)});
export const Root: React.FC = () => (<>
  <Composition id="Talis" component={Talis as any} width={1080} height={1920} fps={30} durationInFrames={300}
    defaultProps={{dur: 10, video: '', blocos: []} as any} calculateMetadata={meta} />
  <Composition id="JP" component={JP as any} width={1080} height={1920} fps={30} durationInFrames={300}
    defaultProps={{dur: 10, video: '', words: [], planos: [], origem: '50% 40%', blocos: [], legY: 1300, editY: 300} as any} calculateMetadata={meta} />
</>);
