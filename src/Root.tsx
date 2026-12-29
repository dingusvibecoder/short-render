import React from 'react';
import {Composition} from 'remotion';
import {Sahara} from './sahara/Full';
export const Root: React.FC = () => <Composition id="Sahara" component={Sahara} width={1080} height={1920} fps={30} durationInFrames={1228} />;
