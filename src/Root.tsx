import React from 'react';
import {Composition} from 'remotion';
import {Charge} from './charge/Full';
export const Root: React.FC = () => <Composition id="Charge" component={Charge} width={1080} height={1920} fps={30} durationInFrames={1025} />;
