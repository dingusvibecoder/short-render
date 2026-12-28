import React from 'react';
import {Composition} from 'remotion';
import {LookUp} from './lookup/Full';
export const Root: React.FC = () => <Composition id="LookUp" component={LookUp} width={1080} height={1920} fps={30} durationInFrames={2741} />;
