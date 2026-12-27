import React from 'react';
import {Composition} from 'remotion';
import {VendVid} from './vend/Full';
export const Root: React.FC = () => <Composition id="VendVid" component={VendVid} width={1080} height={1920} fps={30} durationInFrames={456} />;
