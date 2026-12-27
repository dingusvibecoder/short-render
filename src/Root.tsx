import React from 'react';
import {Composition} from 'remotion';
import {FreezeVid} from './freeze/Full';
export const Root: React.FC = () => <Composition id="FreezeVid" component={FreezeVid} width={1080} height={1920} fps={30} durationInFrames={432} />;
